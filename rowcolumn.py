# this file handles visual display of the board with row and column labels.

from board import BOARD_SIZE

def print_board(board):
    # Print column letters
    letters = [chr(ord('a') + i) for i in range(BOARD_SIZE)]
    print("   " + " ".join(letters))
    print("  " + "-" * (2 * BOARD_SIZE - 1))
    
    # Print rows with numbers
    for i, row in enumerate(board, start=1):
        print(f"{i}| " + " ".join(row))
    print()
