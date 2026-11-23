from domain.model.game import Game as DomainGame
from domain.model.board import Board as DomainBoard
from datasource.model.game import Game as DatasourceGame

import copy

def domain_to_datasource(domain_game):
    datasource_game = DatasourceGame(id=domain_game.id, board=copy.deepcopy(domain_game.board.cells), mode=domain_game.mode, status=domain_game.status, player_x_id=domain_game.player_x_id, player_o_id=domain_game.player_o_id)
    return datasource_game

def datasource_to_domain(datasource_game):
    domain_board = DomainBoard(datasource_game.board)
    domain_game = DomainGame(datasource_game.id, copy.deepcopy(domain_board), datasource_game.mode, datasource_game.status, datasource_game.player_x_id, datasource_game.player_o_id)
    return domain_game

