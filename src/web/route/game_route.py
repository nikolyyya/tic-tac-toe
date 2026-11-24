from web.module.flask_app import app
from flask import request, jsonify, render_template, g
from di.container import container
from web.mapper.game_mapper import domain_to_web
from domain.exception.game_not_found_error import GameNotFoundError

game_service = container.game_service
user_auth = container.user_auth


WINNER_STATUSES = {0: "draw", 1: "win x", 2: "win o"}


def game_response(game, winner=None):
    web_game = domain_to_web(game)

    if web_game.status == "move x":
        current_player_id = web_game.player_x_id
    elif web_game.status == "move o":
        current_player_id = web_game.player_o_id
    else:
        current_player_id = None

    if web_game.status == "win x":
        winner_id = web_game.player_x_id
    elif web_game.status == "win o":
        winner_id = web_game.player_o_id
    else:
        winner_id = None

    response = {
        "id": web_game.id,
        "cells": web_game.board.cells,
        "mode": web_game.mode,
        "status": web_game.status,
        "player_x_id": web_game.player_x_id,
        "player_o_id": web_game.player_o_id,
        "current_player_id": current_player_id,
        "winner_id": winner_id
    }
    if winner is not None:
        response.update(game_over=True, winner=winner, status=WINNER_STATUSES[winner])
    return jsonify(response)


@app.route('/game/<id>', methods=['POST'])
@user_auth
def handle_game_move(id):
    data = request.get_json(silent=True)
    cells = data.get("cells") if isinstance(data, dict) else None

    try:
        game = game_service.get_game(id)
    except GameNotFoundError:
        return jsonify({"error": "Game not found"}), 404

    expected_symbol = {"move x": 1, "move o": 2}.get(game.status)
    if expected_symbol is None or game_service.is_game_over(game):
        return jsonify({"error": "Game is not accepting moves"}), 409

    expected_player_id = (game.player_x_id if expected_symbol == 1 else game.player_o_id)

    if g.user_id != expected_player_id:
        return jsonify({"error": "It's not your turn"}), 403

    if not game_service.validate_board(game.board.cells, cells, expected_symbol):
        return jsonify({"error": "The board is not validated"}), 400

    game.board.cells = cells
    winner = game_service.get_winner(game)

    if winner == -1 and game.mode == "computer":
        game = game_service.get_next_move(game)
        winner = game_service.get_winner(game)

    if winner == -1:
        winner = None

    if winner is not None:
        game.status = WINNER_STATUSES[winner]
    elif game.mode == "computer" or expected_symbol == 2:
        game.status = "move x"
    else:
        game.status = "move o"

    game_service.save_move(game)
    return game_response(game, winner)


@app.route('/game', methods=['POST'])
@user_auth
def create_game():
    data = request.get_json(silent=True)
    mode = data.get("mode") if isinstance(data, dict) else None
    player_x_id = g.user_id
    if mode not in ("computer", "player"):
        return jsonify({"error": "Invalid game mode"}), 400

    new_game = game_service.create_game(mode, player_x_id)
    return game_response(new_game)

@app.route('/game/<id>/join', methods=["POST"])
@user_auth
def join_game(id):
    game = game_service.get_game(id)
    if game.status == "wait 2 player" and g.user_id != game.player_x_id:
        game.player_o_id = g.user_id
        game.status = "move x"
        game_service.save_move(game)
        return game_response(game)

    return jsonify({"error": "Joining isn't available"}), 404

@app.route('/games/available', methods=["GET"])
@user_auth
def available_games():
    game_repository = container.game_repository
    games = game_repository.get_available_games()
    return jsonify([{"id": str(game.id)} for game in games])



@app.route('/game/<id>', methods=['GET'])
def show_game(id):
    return render_template('game.html', game_id=id)


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/game/<game_id>/state', methods=['GET'])
@user_auth
def get_game_state(game_id):
    try:
        domain_game = game_service.get_game(game_id)
    except GameNotFoundError:
        return jsonify({'error': 'Game not found'}), 404

    if domain_game.status == "draw":
        winner = 0
    elif domain_game.status == "win x":
        winner = 1
    elif domain_game.status == "win o":
        winner = 2
    else:
        winner = None
    return game_response(domain_game, winner)

@app.route('/signup', methods=['GET'])
def signup_page():
    return render_template('signup.html')


@app.route('/login', methods=['GET'])
def login_page():
    return render_template('login.html')

@app.route('/users/<user_id>', methods = ["GET"])
@user_auth
def get_user(user_id):
    user = container.user_repository.get_by_id(user_id)
    if user is None:
        return jsonify({"error": "User wasn't found"}), 404
    
    return jsonify({"id": user.id, "login": user.login}), 200