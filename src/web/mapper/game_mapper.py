from domain.model.game import Game as DomainGame
from domain.model.board import Board as DomainBoard
from web.model.game import Game as WebGame
from web.model.board import Board as WebBoard

def domain_to_web(domain_game):
    web_board = WebBoard(domain_game.board.cells)
    if domain_game.player_o_id is not None:
        player_o_id = str(domain_game.player_o_id)
    else:
        player_o_id = None
    web_game = WebGame(str(domain_game.id), web_board, domain_game.mode, domain_game.status, str(domain_game.player_x_id), player_o_id)
    return web_game

def web_to_domain(web_game):
    domain_board = DomainBoard(web_game.board.cells)
    domain_game = DomainGame(str(web_game.id), domain_board, web_game.mode, web_game.status, web_game.player_x_id, web_game.player_o_id)
    return domain_game