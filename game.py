from domain import Board

class InvalidColumnError(Exception):
    pass


class GameOverError(Exception):
    pass


class DrawError(Exception):
    pass


class FullColumnError(Exception):
    pass


class Game:
    def __init__(self, board: Board):
        self.board = board
        self.moves_made = 0

    def get_board(self):
        """
        GETS THE BOARD TO RETURN IT
        :return: a list, board
        """
        return self.board

    def count_consecutive(self, row, col, d_row, d_col, piece):
        """
        counts how may consecutive pieces in a line
        :param row: int, num of rows
        :param col: int, num of columns
        :param d_row: direction to check
        :param d_col: direction to check
        :param piece: the piece that moves , ai or player
        :return: the num of pieces
        """
        count = 0
        r, c = row, col
        while 0 <= r < self.board.rows and 0 <= c < self.board.cols and self.board.get_cell(r, c) == piece:
            count += 1
            r += d_row
            c += d_col
        return count

    def check_winner(self, last_row, last_col):
        """
        checks if it is a win
        :param last_row: last row the move was made in , int
        :param last_col: last column the move wa made in, int
        :return: the piece that won, that made the last move, else none
        """
        piece = self.board.get_cell(last_row, last_col)
        if piece == 0:
            return None


        horizontal_count = self.count_consecutive(last_row, last_col, 0, -1, piece) + self.count_consecutive(
            last_row, last_col, 0, 1, piece) - 1
        if horizontal_count >= 4:
            return piece


        vertical_count = self.count_consecutive(last_row, last_col, -1, 0, piece) + self.count_consecutive(
            last_row, last_col, 1, 0, piece) - 1
        if vertical_count >= 4:
            return piece


        diagonal1_count = self.count_consecutive(last_row, last_col, -1, -1, piece) + self.count_consecutive(
            last_row, last_col, 1, 1, piece) - 1
        if diagonal1_count >= 4:
            return piece

        diagonal2_count = self.count_consecutive(last_row, last_col, -1, 1, piece) + self.count_consecutive(
            last_row, last_col, 1, -1, piece) - 1
        if diagonal2_count >= 4:
            return piece

        return None

    def is_valid_location(self, col):
        """
        checks if location is valid, if column is not full
        :param col: the column
        :return: None else raises FULLCOOLUMNERROr
        """
        if col < 0 or col >= self.board.cols:
            raise InvalidColumnError("Column selected is invalid. Please select a valid column.")
        if self.board.get_cell(0, col) != 0:
            raise FullColumnError("Column selected is already full.")

    def next_open_row(self, col):
        """
        Simulates the gravity of the game
        :param col: column on which to put the piece
        :return: the row the piece will fall in
        """
        for row in range(self.board.rows - 1, -1, -1):
            if self.board.get_cell(row, col) == 0:
                return row
        raise FullColumnError("Column selected is already full.")

    def drop_piece(self, col, piece):
        """
        puts the piece into the board
        :param col: column in which to put the piece , int
        :param piece: ai or player , 1 or 2
        :return: None or raises GameOverError or DrawError
        """
        self.is_valid_location(col)
        row = self.next_open_row(col)
        self.board.set_cell(row, col, piece)
        self.moves_made += 1
        winner = self.check_winner(row, col)
        if winner:
            raise GameOverError(f"Player {winner} won!")
        if self.moves_made == self.board.rows * self.board.cols:
            raise DrawError("The game is a draw.")

    def simulate_drop_piece(self, col, piece, simulated_board: Board):
        """
        Function implemented for ai , to check if next moves will lead to a win
        :param col: column in which to put the piece , int
        :param piece: 1 or 2, player or ai
        :param simulated_board: copy of board, type Board
        :return: None
        """

        row = self.next_open_row_simulated(col, simulated_board)
        simulated_board.set_cell(row, col, piece)

    def next_open_row_simulated(self, col, simulated_board: Board):
        """
        Almost identical to next_open_row but for simulated boards
        :param col: int, the col
        :param simulated_board: copy of board, type Board
        :return: the row in which the piece falls into
        """
        for row in range(simulated_board.rows - 1, -1, -1):
            if simulated_board.get_cell(row, col) == 0:
                return row
        raise FullColumnError("Column selected is already full.")
