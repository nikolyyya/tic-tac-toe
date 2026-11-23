from web.model.board import Board

class Game:
    def __init__(self, id, board: Board, mode, status, player_x_id, player_o_id=None):
        self.id = id
        self.board = board
        self.mode = mode
        self.status = status
        self.player_x_id = player_x_id
        self.player_o_id = player_o_id