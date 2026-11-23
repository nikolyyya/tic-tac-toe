from abc import ABC, abstractmethod

class GameService(ABC):

    @abstractmethod
    def get_next_move(self, game):
        pass

    @abstractmethod
    def validate_board(previous_cells, new_cells, expected_symbol):
        pass

    @abstractmethod
    def is_game_over(self, game):
        pass

    @abstractmethod
    def get_winner(self, game):
        pass

    @abstractmethod
    def get_game(self, id):
        pass

    @abstractmethod
    def create_game(self, mode, player_x_id):
        pass

    @abstractmethod
    def save_move(self, game):
        pass