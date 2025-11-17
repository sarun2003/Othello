# This file basically handles board representation, move legality, and flipping logic
# makes Othello board, legal move logic, and disc-flipping mechanics.

# Constants for readability
EMPTY = '.'
BLACK = 'B'
WHITE = 'W'
BOARD_SIZE = 8

# 8 possible directions (N, NE, E, SE, S, SW, W, NW)
DIRECTIONS = [
    (-1, -1), (-1, 0), (-1, 1),
    (0, -1),          (0, 1),
    (1, -1),  (1, 0), (1, 1)
]

def create_board():
    """Create and return a fresh 8x8 board with initial four discs."""
    board = [[EMPTY for _ in range(BOARD_SIZE)] for _ in range(BOARD_SIZE)]
    mid = BOARD_SIZE // 2
    
    # Standard starting position for the game.
    board[mid-1][mid-1] = WHITE
    board[mid][mid] = WHITE
    board[mid-1][mid] = BLACK
    board[mid][mid-1] = BLACK
    return board

def inside_board(row, col):
    """Return True if (row, col) lies inside the 8x8 grid."""
    return 0 <= row < BOARD_SIZE and 0 <= col < BOARD_SIZE

def opponent(color):
    """Return the opposite color."""
    return BLACK if color == WHITE else WHITE

def get_legal_moves(board, color):
    """Return a list of all legal moves for the given player color."""
    moves = []
    for r in range(BOARD_SIZE):
        for c in range(BOARD_SIZE):
            if board[r][c] == EMPTY and is_legal_move(board, color, r, c):
                moves.append((r, c))
    return moves

def is_legal_move(board, color, row, col):
    """Check if placing a piece of 'color' at (row, col) is a valid move."""
    opp = opponent(color)
    if board[row][col] != EMPTY:
        return False

    # Checking all 8 directions for a valid capture
    for dr, dc in DIRECTIONS:
        r, c = row + dr, col + dc
        found_opponent = False
        while inside_board(r, c) and board[r][c] == opp:
            found_opponent = True
            r += dr
            c += dc
        if found_opponent and inside_board(r, c) and board[r][c] == color:
            return True
    return False

def make_move(board, color, row, col):
    """
    Apply the move (row, col) for 'color' if legal.
    Returns True if successful, False otherwise.
    """
    if not is_legal_move(board, color, row, col):
        return False
    board[row][col] = color
    flip_discs(board, color, row, col)
    return True

def flip_discs(board, color, row, col):
    """Flip captured opponent discs after a valid move."""
    opp = opponent(color)
    for dr, dc in DIRECTIONS:
        discs_to_flip = []
        r, c = row + dr, col + dc
        while inside_board(r, c) and board[r][c] == opp:
            discs_to_flip.append((r, c))
            r += dr
            c += dc
        
        # Flip will begin only if this direction ends with player's own color
        if inside_board(r, c) and board[r][c] == color:
            for (fr, fc) in discs_to_flip:
                board[fr][fc] = color
