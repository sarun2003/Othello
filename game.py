# This file controls turn order, player input, move validation, and game-over conditions

from board import create_board, get_legal_moves, make_move, opponent, BOARD_SIZE, EMPTY

def has_moves(board, color):
    """Check whether a given color has any legal moves."""
    return len(get_legal_moves(board, color)) > 0

def is_game_over(board):
    """Game ends when neither player can move."""
    from board import BLACK, WHITE
    return not has_moves(board, BLACK) and not has_moves(board, WHITE)

def count_discs(board):
    """Return the total number of discs for both players."""
    from board import BLACK, WHITE
    b = sum(row.count(BLACK) for row in board)
    w = sum(row.count(WHITE) for row in board)
    return b, w

def play_turn(board, color):
    """
    Handle a single player's turn.
    Prompts input in '1a', '3c' format and validates it.
    Returns next color to play.
    """
    moves = get_legal_moves(board, color)
    if not moves:
        print(f"{color} has no legal moves — pass.")
        return opponent(color)

    # Displays all valid moves in readable format
    print(f"\n{color}'s turn. Legal moves: ", end="")
    readable_moves = [f"{r+1}{chr(ord('a') + c)}" for (r, c) in moves]
    print(readable_moves)

    move_input = input("Enter move: ").strip().lower()

    # Input format validation
    if len(move_input) < 2:
        print("Invalid input. Try again.")
        return color

    row_part = move_input[:-1]
    col_part = move_input[-1]

    if not row_part.isdigit() or not ('a' <= col_part <= chr(ord('a') + BOARD_SIZE - 1)):
        print("Invalid format. Use like 3c or 6f.")
        return color

    # Convert to (row, col)
    r = int(row_part) - 1
    c = ord(col_part) - ord('a')

    # Check bounds and legality
    if not (0 <= r < BOARD_SIZE and 0 <= c < BOARD_SIZE):
        print("Move out of range.")
        return color

    if not make_move(board, color, r, c):
        print("Illegal move. Try again.")
        return color

    # Move successful, in that case: next player's turn
    return opponent(color)
