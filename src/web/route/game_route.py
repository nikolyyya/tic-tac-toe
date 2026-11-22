from web.module.flask_app import app
from flask import request, jsonify, render_template
from di.container import container
from web.mapper.game_mapper import domain_to_web, web_to_domain
from web.model.board import Board
from web.model.game import Game
from domain.model.game import Game as DomainGame
from domain.exception.game_not_found_error import GameNotFoundError

game_service = container.game_service
user_auth = container.user_auth


@app.route('/game/<id>', methods=['POST'])
@user_auth
def handle_game_move(id):
    try:
        data = request.json
        cells = data["cells"]
        board = Board(cells)
        game = Game(id, board)
        domain_game = web_to_domain(game)

        if not game_service.validate_board(domain_game):
            return jsonify({'error': "The board is not validated"}), 400

        game_service.save_move(domain_game)

        if game_service.is_game_over(domain_game):
            winner = game_service.get_winner(domain_game)
            web_game = domain_to_web(domain_game)
            return jsonify({
                "id": web_game.id,
                "cells": web_game.board.cells,
                "game_over": True,
                "winner": winner
            })

        new_game = game_service.get_next_move(domain_game)
        game_service.save_move(new_game)

        if game_service.is_game_over(new_game):
            winner = game_service.get_winner(new_game)
            web_game = domain_to_web(new_game)
            return jsonify({
                "id": web_game.id,
                "cells": web_game.board.cells,
                "game_over": True,
                "winner": winner
            })
        else:
            web_game = domain_to_web(new_game)
            return jsonify({
                "id": web_game.id,
                "cells": web_game.board.cells
            })

    except GameNotFoundError:
        return jsonify({'error': 'Game not found'}), 404

    
@app.route('/game', methods=['POST'])
@user_auth
def create_game():
    game = domain_to_web(game_service.create_game())
    return jsonify({"id":game.id, "cells":game.board.cells})


@app.route('/game/<id>', methods=['GET'])
@user_auth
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
    
    web_game = domain_to_web(domain_game)

    response = {"id": web_game.id, "cells": web_game.board.cells}
    if game_service.is_game_over(domain_game):
        response["game_over"] = True
        response["winner"] = game_service.get_winner(domain_game)
    return jsonify(response)

@app.route('/signup', methods=['GET'])
def signup_page():
    return render_template('signup.html')


@app.route('/login', methods=['GET'])
def login_page():
    return render_template('login.html')
