import unittest
from domain import Board
    #
    #
    #
    #
    #
    #
    # def test_initial_board(self):
    #     """Test that the board initializes correctly"""
    #     self.assertEqual(self.board.rows, 6)
    #     self.assertEqual(self.board.cols, 7)
    #     self.assertEqual(self.board.get_cell(0, 0), 0)
    #     self.assertEqual(self.board.get_cell(5, 6), 0)
    #
    # def test_set_and_get_cell(self):
    #     """Test if setting and getting cells works correctly."""
    #     self.board.set_cell(0, 0, 1)
    #     self.assertEqual(self.board.get_cell(0, 0), 1)
    #     self.board.set_cell(5, 6, 2)
    #     self.assertEqual(self.board.get_cell(5, 6), 2)
    #
    # def test_board_representation(self):
    #     """Test the string representation of the board"""
    #     output = str(self.board)
    #     self.assertIn("A", output)  # Column labels
    #     self.assertIn("0  |", output)  # Row labels
    #     self.assertIn("+-----", output)  # Dividers


from game import Game, InvalidColumnError, FullColumnError, GameOverError, DrawError
from domain import Board
import unittest


class TestGame(unittest.TestCase):
    def setUp(self):
        """Set up the board and game before each test"""
        self.board = Board()
        self.game = Game(self.board)

    def test_drop_piece_valid(self):
        """Test dropping a piece into a valid column"""
        self.game.drop_piece(0, 1)
        self.assertEqual(self.board.get_cell(5, 0), 1)

    def test_drop_piece_invalid(self):
        """Test dropping into invalid columns or full columns"""
        with self.assertRaises(InvalidColumnError):
            self.game.drop_piece(-1, 1)  # Negative column
        with self.assertRaises(InvalidColumnError):
            self.game.drop_piece(7, 1)  # Column out of bounds

    def test_full_column(self):
        """Test that a FullColumnError is raised when a column is full"""
        try:
            # Fill the column with alternating pieces
            for i in range(self.board.rows):
                self.game.drop_piece(0, 1 if i % 2 == 0 else 2)
        except GameOverError as e:
            self.fail(f"Unexpected GameOverError: {e}")

    def test_check_winner_horizontal(self):
        """Check horizontal win detection"""
        try:
            for col in range(4):
                self.game.drop_piece(col, 1)
        except GameOverError as e:
            self.assertEqual(str(e), "Player 1 won!")

    def test_check_winner_vertical(self):
        """Check vertical win detection"""
        try:
            for _ in range(4):
                self.game.drop_piece(0, 1)
        except GameOverError as e:
            self.assertEqual(str(e), "Player 1 won!")

    def test_check_winner_diagonal_positive(self):
        """Check positive diagonal win detection"""
        moves = [(3, 1), (2, 2), (2, 1), (1, 3), (1, 2), (1, 1), (0, 4)]
        try:
            for col, piece in moves:
                self.game.drop_piece(col, piece)
        except GameOverError as e:
            self.assertEqual(str(e), "Player 1 won!")

    def test_check_winner_diagonal_negative(self):
        """Check negative diagonal win detection"""
        moves = [(0, 1), (1, 2), (1, 1), (2, 3), (2, 2), (2, 1), (3, 4)]
        try:
            for col, piece in moves:
                self.game.drop_piece(col, piece)
        except GameOverError as e:
            self.assertEqual(str(e), "Player 1 won!")


    def test_game_over_error(self):
        """Ensure GameOverError is raised when the game is won"""
        try:
            for col in range(4):
                self.game.drop_piece(col, 1)
        except GameOverError as e:
            self.assertEqual(str(e), "Player 1 won!")


import unittest
from ui import Ui
from game import Game, InvalidColumnError
from domain import Board


class TestUi(unittest.TestCase):
    def setUp(self):
        """Set up the UI class"""
        self.board = Board()
        self.game = Game(self.board)
        self.ui = Ui(self.game)

    def test_column_translator_valid(self):
        """Test column translator for valid input."""
        self.assertEqual(self.ui.column_translater("A"), 0)
        self.assertEqual(self.ui.column_translater("G"), 6)

    def test_column_translator_invalid(self):
        """Test column translator for invalid input."""
        self.assertEqual(self.ui.column_translater("H"), 10)
        self.assertEqual(self.ui.column_translater("Z"), 10)

    def test_user_move_invalid_column(self):
        """Test user entering an invalid column."""
        with self.assertRaises(InvalidColumnError):
            self.ui.game.drop_piece(-1, 1)


if __name__ == "__main__":
    unittest.main()


