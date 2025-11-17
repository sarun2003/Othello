# Main driver for Othello game loop.
# Handles player turns, AI configuration, and developer options (zz).

from board import create_board, BLACK, WHITE
from game import play_turn, is_game_over, count_discs
from rowcolumn import print_board
from logic import ai_move
from board import get_legal_moves, make_move, opponent, BOARD_SIZE


def main():
    board = create_board()
    current = BLACK  # Black always starts

    print("Select mode:")
    print("1 → Human vs Human")
    print("2 → Human vs AI")
    mode = input("Enter 1 or 2: ").strip()

    # configuration flags
    computer_color = WHITE
    depth = 2  # fixed default
    debug_mode = False
    use_alphabeta = False
    auto_play = False  # for AI vs AI mode

    if mode == "2":
        computer_color = input("Computer plays as (B/W): ").strip().upper()
        print(f"Computer will play as {computer_color} with depth {depth}.\n")

    # Game Loop 
    while not is_game_over(board):
        print_board(board)

        # Human vs Human mode
        if mode == "1":
            current = play_turn(board, current)
            continue

        # Human Vs AI
        if mode == "2":

            # Human turn (unless auto-play or AI color)
            if current != computer_color and not auto_play:
                # show legal moves
                moves = get_legal_moves(board, current)
                readable_moves = [f"{r+1}{chr(ord('a')+c)}" for (r, c) in moves]
                print(f"{current}'s turn. Legal moves: {readable_moves}")
                move = input("Enter move (e.g., 3d) or 'zz' for more options: ").strip().lower()

                # more options/ dev options
                if move == "zz":
                    print("\nDeveloper Options:")
                    print("1. Complete game using AI vs AI")
                    print("2. Toggle debug mode (currently: " + ("ON" if debug_mode else "OFF") + ")")
                    print("3. Toggle Alpha-Beta pruning (currently: " + ("ON" if use_alphabeta else "OFF") + ")")
                    choice = input("Enter choice (1-3): ").strip()
                    if choice == "1":
                        auto_play = True
                        print("Switched to AI vs AI mode.\n")
                    elif choice == "2":
                        debug_mode = not debug_mode
                        print(f"Debug mode is now {'ON' if debug_mode else 'OFF'}.\n")
                    elif choice == "3":
                        use_alphabeta = not use_alphabeta
                        print(f"Alpha-Beta pruning is now {'ON' if use_alphabeta else 'OFF'}.\n")
                    else:
                        print("Invalid developer choice.\n")
                    continue

                # normal move entry
                if len(move) >= 2 and move[:-1].isdigit() and ('a' <= move[-1] <= chr(ord('a') + BOARD_SIZE - 1)):
                    r = int(move[:-1]) - 1
                    c = ord(move[-1]) - ord('a')
                    legal = get_legal_moves(board, current)
                    if (r, c) in legal:
                        make_move(board, current, r, c)
                        current = opponent(current)
                    else:
                        print("Illegal move. Try again.")
                else:
                    print("Invalid input. Try again.")

            # AI turn
            else:
                print(f"AI ({current}) is thinking... (Depth: {depth})")
                current = ai_move(board, current, depth=depth, use_alphabeta=use_alphabeta, debug=debug_mode)

        else:
            print("Invalid mode. Restart and choose 1 or 2.")
            break

        # Continue AI vs AI automatically if auto_play is True
        if auto_play and not is_game_over(board):
            print(f"AI ({current}) is thinking... (Depth: {depth})")
            current = ai_move(board, current, depth=depth, use_alphabeta=use_alphabeta, debug=debug_mode)

    # End of the game.
    b, w = count_discs(board)
    print_board(board)
    print(f"Game Over! BLACK: {b}, WHITE: {w}")
    if b > w:
        print("BLACK wins!")
    elif w > b:
        print("WHITE wins!")
    else:
        print("It's a tie!")


if __name__ == "__main__":
    main()
