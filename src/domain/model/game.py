import uuid
from domain.model.board import Board

class Game:
    def __init__(self, id: uuid.UUID, board: Board, mode: str, status: str, player_x_id: uuid.UUID, player_o_id: uuid.UUID | None):
        self.id = id
        self.board = board
        self.mode = mode
        self.status = status
        self.player_x_id = player_x_id
        self.player_o_id = player_o_id

    @staticmethod
    def new(mode, player_x_id):
        new_id = uuid.uuid4()
        if mode=="computer":
            status_text = "move x"
        else:
            status_text = "wait 2 player"
        return Game(new_id, Board.empty(), mode, status=status_text, player_x_id=player_x_id, player_o_id=None)
