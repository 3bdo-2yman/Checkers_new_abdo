"""
=====================================================================
 GAME RULES 1 : BASICS & SETUP   (game_rules_1.py)
=====================================================================
"""

BOARD_SIZE = 8
RED = "red"        # human player (bottom of the board)
BLACK = "black"    # computer (top of the board)
DRAW_LIMIT = 40    # moves without progress before a draw


def opponent(color):
    """Return the other player's color."""
    return BLACK if color == RED else RED


def inside(row, col):
    """True if (row, col) is a valid square on the board."""
    return 0 <= row < BOARD_SIZE and 0 <= col < BOARD_SIZE


def forward_step(color):
    """RED moves up (row decreases), BLACK moves down (row increases)."""
    return -1 if color == RED else 1


class Piece:
    """A single checker piece: it has a color and may be a king."""

    def __init__(self, color, king=False):
        self.color = color
        self.king = king

    def directions(self):
        """Row directions this piece may move in."""
        if self.king:
            return (-1, 1)
        return (forward_step(self.color),)

    def __repr__(self):
        if self.color == RED:
            return "R" if self.king else "r"
        return "B" if self.king else "b"


class Move:
    """
    A complete move.
    path     : list of squares visited, e.g. [(5,0), (3,2), (1,4)]
    captured : list of enemy squares removed during the move
    """

    def __init__(self, path, captured=None):
        self.path = path
        self.captured = captured if captured is not None else []

    @property
    def start(self):
        return self.path[0]

    @property
    def end(self):
        return self.path[-1]

    def is_capture(self):
        return len(self.captured) > 0

    def __repr__(self):
        return f"Move({self.path}, captured={self.captured})"


class BoardSetup:
    def __init__(self):
        self.grid = [[None] * BOARD_SIZE for _ in range(BOARD_SIZE)]
        self.setup()

    def setup(self):
        """Place the starting pieces on the dark squares."""
        for row in range(BOARD_SIZE):
            for col in range(BOARD_SIZE):
                is_dark = (row + col) % 2 == 1
                if is_dark and row < 3:
                    self.grid[row][col] = Piece(BLACK)
                elif is_dark and row > 4:
                    self.grid[row][col] = Piece(RED)

    def copy(self):
        """Fast copy used by the AI."""
        new_board = self.__class__.__new__(self.__class__)
        new_board.grid = [row[:] for row in self.grid]
        return new_board

    def get(self, row, col):
        """Return the piece at (row, col) or None."""
        return self.grid[row][col]

    def count(self, color):
        """Number of pieces of the given color."""
        total = 0
        for row in self.grid:
            for piece in row:
                if piece is not None and piece.color == color:
                    total += 1
        return total

    def print_board(self):
        """Helper to visualize the board in console for testing."""
        print("  0 1 2 3 4 5 6 7")
        for r in range(BOARD_SIZE):
            row_str = f"{r} "
            for c in range(BOARD_SIZE):
                p = self.grid[r][c]
                row_str += (str(p) if p else ".") + " "
            print(row_str)