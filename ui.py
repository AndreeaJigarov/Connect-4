import math
import random

from game import Game, InvalidColumnError, FullColumnError, GameOverError, DrawError
from domain import Board
import math


class Ui:
    def __init__(self, game: Game):
        self.game = game


    def column_translater(self, column:str):
        """
         translates the row that was given by the player into tha column indices
        :param column: type str
        :return: the value in int
        """
        if column == "a" or column == "A":
            return 0
        elif column == "b" or column == "B":
            return 1
        elif column == "c" or column == "C":
            return 2
        elif column == "d" or column == "D":
            return 3
        elif column == "e" or column == "E":
            return 4
        elif column == "f" or column == "F":
            return 5
        elif column == "g" or column == "G":
            return 6
        else :
            return 10


    def score_position(self, board: Board, piece):
        """
        calculates the score of a move, for calculating the smart moves of ai
        :param board: copy of board
        :param piece: ai or player piece
        :return: the score
        """

        opponent_piece = 1 if piece == 2 else 2
        score = 0
        center_column = [row[self.game.board.cols // 2] for row in board.board]
        center_count = center_column.count(piece)
        score += center_count * 4


        for row in board.board:
            for col in range(board.cols - 3):
                window = row[col:col + 4]
                score += self.evaluate_window(window, piece, opponent_piece)

        for col in range(board.cols):
            column_array = [board.get_cell(row, col) for row in range(board.rows)]
            for row in range(board.rows - 3):
                window = column_array[row:row + 4]
                score += self.evaluate_window(window, piece, opponent_piece)


        for row in range(board.rows - 3):
            for col in range(board.cols - 3):
                window = [board.get_cell(row + i, col + i) for i in range(4)]
                score += self.evaluate_window(window, piece, opponent_piece)


        for row in range(board.rows - 3):
            for col in range(3, board.cols):
                window = [board.get_cell(row + i, col - i) for i in range(4)]
                score += self.evaluate_window(window, piece, opponent_piece)

        return score

    def evaluate_window(self, window, piece, opponent_piece):
        """
        gives the numerical values to the score function , evaluates the points
        :param window: window
        :param piece: ai or player piece
        :param opponent_piece: player or ai piece
        :return: the score value
        """

        score = 0
        if window.count(piece) == 4:  # AI wins!
            score += 100
        elif window.count(piece) == 3 and window.count(0) == 1:
            score += 10
        elif window.count(piece) == 2 and window.count(0) == 2:
            score += 5

        if window.count(opponent_piece) == 4:  # Opponent wins!
            score -= 100
        elif window.count(opponent_piece) == 3 and window.count(0) == 1:
            score -= 10
        elif window.count(opponent_piece) == 2 and window.count(0) == 2:
            score -= 5

        return score


    def draw_board(self):
        """
        displays the board
        :return:
        """
        print(self.game.get_board())

    def valid_columns(self):
        """
        gets the valid columns of the board
        :return: list of columns
        """
        return [col for col in range(self.game.board.cols) if self.game.board.get_cell(0, col) == 0]

    def is_terminal_node(self):
        """
        checks if the move terminates the game
        :return:
        """
        return len(self.valid_columns()) == 0

    def is_terminal_node_simulated(self, board: Board):
        """
        same as is terminal node but for simulated board
        :param board: copy of board
        :return:
        """
        return self.check_win_simulated(board, 1) or self.check_win_simulated(board, 2) or len([col for col in range(board.cols) if board.get_cell(0, col) == 0]) == 0

    def check_win_simulated(self, board: Board, piece):
        """2
        checks if the move wins the game, for the simulated board
        :param board: copy of board
        :param piece: ai or player piece
        :return: bool
        """
        for row in range(board.rows):
            for col in range(board.cols - 3):
                if all(board.get_cell(row, col + i) == piece for i in range(4)):
                    return True

        for col in range(board.cols):
            for row in range(board.rows - 3):
                if all(board.get_cell(row + i, col) == piece for i in range(4)):
                    return True

        for row in range(board.rows - 3):
            for col in range(board.cols - 3):
                if all(board.get_cell(row + i, col + i) == piece for i in range(4)):
                    return True

        for row in range(board.rows - 3):
            for col in range(3, board.cols):
                if all(board.get_cell(row + i, col - i) == piece for i in range(4)):
                    return True

        return False

    def minimax(self, board, depth, alpha, beta, maximizing_player, player_piece, ai_piece):
        """
        the main function for ai that recursively checks the best move to win
        :param board: copy of board
        :param depth: int, the number of moves it calculates in advance
        :param alpha: for minimizing score, ai
        :param beta: for maximizing score, player
        :param maximizing_player: bool
        :param player_piece: bool
        :param ai_piece: the piece ai plays with
        :return: best move, int index of col
        """
        valid_columns = [col for col in range(board.cols) if
                         board.get_cell(0, col) == 0]
        is_terminal = self.is_terminal_node_simulated(board)

        if depth == 0 or is_terminal:
            if is_terminal:
                if self.check_win_simulated(board, ai_piece):
                    return None, 1000000
                elif self.check_win_simulated(board, player_piece):
                    return None, -1000000
                else:
                    return None, 0
            else:
                return None, self.score_position(board, ai_piece)

        if maximizing_player:
            value = -math.inf
            best_col = random.choice(valid_columns)
            for col in valid_columns:
                temp_board = board.copy()
                try:
                    self.game.simulate_drop_piece(col, ai_piece, temp_board)
                    new_score = self.minimax(temp_board, depth - 1, alpha, beta, False, player_piece, ai_piece)[1]
                    if new_score > value:
                        value = new_score
                        best_col = col
                    alpha = max(alpha, value)
                    if alpha >= beta:
                        break
                except FullColumnError:
                    continue
            return best_col, value

        else:
            value = math.inf
            best_col = random.choice(valid_columns)
            for col in valid_columns:
                temp_board = board.copy()
                try:
                    self.game.simulate_drop_piece(col, player_piece, temp_board)
                    new_score = self.minimax(temp_board, depth - 1, alpha, beta, True, player_piece, ai_piece)[1]
                    if new_score < value:
                        value = new_score
                        best_col = col
                    beta = min(beta, value)
                    if alpha >= beta:
                        break
                except FullColumnError:
                    continue
            return best_col, value

    def computer_move(self, piece):
        """
        makes the move of comp and prints
        :param piece: piece comp plays with, 1 or 2 type int
        :return:
        """
        col, _ = self.minimax(self.game.board, 1, -math.inf, math.inf, True, 3 - piece, piece)
        try:
            self.game.drop_piece(col, piece)
        except FullColumnError:
            print(f"AI tried to play an invalid move at {col}. Skipping turn.")


    def user_move(self, piece):
        """
        gets the move of user and prints
        :param piece: piece user plays with
        :return:
        """
        while True:
            try:
                col = input("Enter column (A-G): ").strip()
                col = self.column_translater(col)
                self.game.drop_piece(col, piece)
                break
            except InvalidColumnError as e:
                print(e)
            except FullColumnError as e:
                print(e)
            except ValueError:
                print("Please enter a valid column letter between A and G.")

    def start_game(self):
        """
        starts the game
        :return:
        """
        print("Please pick your piece (1 or 2): ")
        piece1 = int(input(">").strip())
        piece2 = 2 if piece1 == 1 else 1

        self.draw_board()
        if piece1 == 1:
            while True:
                try:
                    print("Your move:")
                    self.user_move(piece1)
                    self.draw_board()

                    print("Computer's move:")
                    self.computer_move(piece2)
                    self.draw_board()
                except GameOverError as e:
                    self.draw_board()
                    print(e)
                    break
                except DrawError as e:
                    self.draw_board()
                    print(e)
                    break
        else:
            while True:
                try:

                    print("Computer's move:")
                    self.computer_move(piece2)
                    self.draw_board()

                    print("Your move:")
                    self.user_move(piece1)
                    self.draw_board()

                except GameOverError as e:
                    self.draw_board()
                    print(e)
                    break
                except DrawError as e:
                    self.draw_board()
                    print(e)
                    break


if __name__ == "__main__":
    board = Board()
    game = Game(board)
    ui = Ui(game)
    ui.start_game()