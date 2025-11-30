import copy


class Board(object):
    def __init__(self):
        self.__rows = 6
        self.__cols = 7
        self.__board = [[0 for col in range(self.__cols)] for row in range(self.__rows)]

    @property
    def board(self):
        return self.__board

    @board.setter
    def board(self, board):
        self.__board = board

    @property
    def rows(self):
        return self.__rows

    @property
    def cols(self):
        return self.__cols

    def get_cell(self, row, col):
        return self.board[row][col]

    def set_cell(self, row, col, value):
        self.board[row][col] = value

    def copy(self):
        new_board = Board()
        new_board.board = [row[:] for row in self.board]
        return new_board

    def __str__(self):
        result = ""
        result += "\n      A     B     C     D     E     F     G     "
        for x in range(self.__rows):
            result += "\n   +-----+-----+-----+-----+-----+-----+-----+  \n"
            result += f"{x}  |"
            for y in range(self.__cols):
                if self.__board[x][y] == 0:
                    character = "     |"
                elif self.__board[x][y] == 1:
                    character = " 🔵  |"
                elif self.__board[x][y] == 2:
                    character = " 🔴  |"
                result += character
        result += "\n   +-----+-----+-----+-----+-----+-----+-----+  "
        return result

    def __repr__(self):
        return self.__str__()
