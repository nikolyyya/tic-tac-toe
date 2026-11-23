from domain.service.game_service import GameService
from datasource.repository.constructor_repository import GameRepository
from domain.model.game import Game
from domain.model.board import Board
from domain.exception.game_not_found_error import GameNotFoundError

class GameServiceImpl(GameService):
    def __init__(self, repository: GameRepository):
        self.repository = repository

    def is_game_over(self, game: Game):
        if game.status in ("draw", "win x", "win o"):
            return True
        return False

    @staticmethod
    def validate_board(previous_cells, new_cells, expected_symbol):
        if not isinstance(new_cells, list) or len(new_cells) != 3:
            return False

        count_change = 0
        for i in range(3):
            new_row = new_cells[i]
            if not isinstance(new_row, list) or len(new_row) != 3:
                return False

            for j in range(3):
                new_cell = new_row[j]
                if type(new_cell) is not int:
                    return False

                previous_cell = previous_cells[i][j]
                if new_cell != previous_cell:
                    if previous_cell != 0 or new_cell != expected_symbol:
                        return False
                    count_change += 1

        return count_change == 1
    
    @staticmethod
    def computer_step(cells):
        count1 = count2 = 0
        result = 0
        for i in range(3):
            for j in range(3):
                if cells[i][j] == 1:
                    count1 +=1
                if cells[i][j] == 2:
                    count2 +=1
        if count1 == count2:
            result = 1
        else:
            result = 2
        return result
    
    @staticmethod
    def check_winner(cells):
        result = -1
        not_empty = 0
        for i in range(3):
            if cells[0][i] == cells[1][i] and cells[2][i] == cells[1][i] and cells[0][i]==1:
                result = 1
                break
            
        if result==-1:
            for i in range(3):
                if cells[i][0] == cells[i][1] and cells[i][2] == cells[i][1] and cells[i][0]==1:
                    result = 1
                    break

        if result==-1:
            for i in range(3):
                if cells[0][i] == cells[1][i] and cells[2][i] == cells[1][i] and cells[0][i]==2:
                    result = 2
                    break
            
        if result==-1:
            for i in range(3):
                if cells[i][0] == cells[i][1] and cells[i][2] == cells[i][1] and cells[i][0]==2:
                    result = 2
                    break
                
        if result==-1:
            if cells[0][0]==cells[1][1] and cells[1][1]==cells[2][2] and cells[0][0]==1:
                result = 1
        
        if result==-1:
            if cells[0][0]==cells[1][1] and cells[1][1]==cells[2][2] and cells[0][0]==2:

                result = 2
            
        if result==-1:
            if cells[0][2]==cells[1][1] and cells[1][1]==cells[2][0] and cells[2][0]==1:
                result = 1
            
        if result==-1:
            if cells[0][2]==cells[1][1] and cells[1][1]==cells[2][0] and cells[2][0]==2:
                result = 2

        if result==-1:
            for i in range(3):
                for j in range(3):
                    if cells[i][j]!=0:
                        not_empty += 1

        if not_empty == 9:
            result = 0
        return result

    @staticmethod
    def minimax(step, cells, depth, is_maximum):
        result = GameServiceImpl.check_winner(cells)
        if result!=-1:
            if result == step:
                return 100 - depth
            elif result == 0:
                return 0
            else:
                return -100 + depth
        else:
            if is_maximum:
                best = -10**10
                for i in range(3):
                    for j in range(3):
                        if cells[i][j] == 0:
                            cells[i][j] = step
                            score = GameServiceImpl.minimax(step, cells, depth+1, False)
                            best = max(best, score)
                            cells[i][j] = 0
                return best
            else:
                best = 10**10
                for i in range(3):
                    for j in range(3):
                        if cells[i][j] == 0:
                            cells[i][j] = 1 if step == 2 else 2
                            score = GameServiceImpl.minimax(step, cells, depth+1, True)
                            best = min(best, score)
                            cells[i][j] = 0
                return best
        
        
    
    
    def get_next_move(self, game: Game):
        current_cells = game.board.cells
        change_cells = [current_cells[y].copy() for y in range(3)]
        best_score = -10**10
        best_move = None
        step = self.computer_step(change_cells)
        for i in range(3):
            for j in range(3):
                if change_cells[i][j] == 0:
                    change_cells[i][j] = step
                    score = self.minimax(step, change_cells, 0, False)
                    change_cells[i][j] = 0
                    if score > best_score:
                        best_score = score
                        best_move = (i, j)
        change_cells[best_move[0]][best_move[1]] = step
        new_board = Board(change_cells)
        new_game = Game(game.id, new_board, game.mode, game.status, game.player_x_id, None)
        return new_game
    
    def get_winner(self, game):
        return GameServiceImpl.check_winner(game.board.cells)

    def get_game(self, id):
        game = self.repository.get(id)
        if game is None:
            raise GameNotFoundError()
        return game

    def create_game(self, mode, player_x_id):
        new_game = Game.new(mode, player_x_id)
        self.repository.save(new_game)
        return new_game

    def save_move(self, game):
        self.repository.save(game)