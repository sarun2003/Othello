# Contains AI logic for Othello/Reversi.
# Implements Mini-Max, optional Alpha-Beta pruning, heuristic evaluation, and detailed debug tracing.

import copy
from board import get_legal_moves, make_move, opponent
from game import is_game_over
from board import BLACK, WHITE

# Global counter for number of nodes explored
nodes_explored = 0


# heuristic functions
def evaluate(board, color):
    """Heuristic evaluation based on disc difference, mobility, and corners."""
    global nodes_explored
    nodes_explored += 1

    opp = opponent(color)

    my_discs = sum(row.count(color) for row in board)
    opp_discs = sum(row.count(opp) for row in board)
    disc_diff = my_discs - opp_discs

    my_moves = len(get_legal_moves(board, color))
    opp_moves = len(get_legal_moves(board, opp))
    mobility = my_moves - opp_moves

    corners = [(0, 0), (0, 7), (7, 0), (7, 7)]
    my_corners = sum(board[r][c] == color for r, c in corners)
    opp_corners = sum(board[r][c] == opp for r, c in corners)
    corner_value = 25 * (my_corners - opp_corners)

    return 10 * disc_diff + 15 * mobility + corner_value


# minimax algo
def minimax(board, depth, maximizing_color, current_color, debug=False, indent=0):
    """Recursive Mini-Max algorithm."""
    global nodes_explored
    if depth == 0 or is_game_over(board):
        score = evaluate(board, maximizing_color)
        if debug:
            print("  " * indent + f"-> Leaf Node. Heuristic value: {score}")
        return score, None

    legal_moves = get_legal_moves(board, current_color)
    if not legal_moves:
        return minimax(board, depth - 1, maximizing_color, opponent(current_color), debug, indent + 1)

    best_move = None

    if current_color == maximizing_color:
        value = float('-inf')
        for move in legal_moves:
            if debug:
                print("  " * indent + f"Max considering move {chr(ord('A')+move[1])}{move[0]+1}")
            new_board = copy.deepcopy(board)
            make_move(new_board, current_color, move[0], move[1])
            eval_score, _ = minimax(new_board, depth - 1, maximizing_color, opponent(current_color), debug, indent + 1)
            if debug:
                print("  " * indent + f"-> Move {chr(ord('A')+move[1])}{move[0]+1} resulted in score: {eval_score}")
            if eval_score > value:
                value, best_move = eval_score, move
        return value, best_move
    else:
        value = float('inf')
        for move in legal_moves:
            if debug:
                print("  " * indent + f"Min considering move {chr(ord('A')+move[1])}{move[0]+1}")
            new_board = copy.deepcopy(board)
            make_move(new_board, current_color, move[0], move[1])
            eval_score, _ = minimax(new_board, depth - 1, maximizing_color, opponent(current_color), debug, indent + 1)
            if debug:
                print("  " * indent + f"-> Move {chr(ord('A')+move[1])}{move[0]+1} resulted in score: {eval_score}")
            if eval_score < value:
                value, best_move = eval_score, move
        return value, best_move


# Alpha beta 
def alphabeta(board, depth, alpha, beta, maximizing_color, current_color, debug=False, indent=0):
    """Mini-Max with Alpha-Beta pruning."""
    global nodes_explored
    if depth == 0 or is_game_over(board):
        score = evaluate(board, maximizing_color)
        if debug:
            print("  " * indent + f"-> Leaf Node. Heuristic value: {score}")
        return score, None

    legal_moves = get_legal_moves(board, current_color)
    if not legal_moves:
        return alphabeta(board, depth - 1, alpha, beta, maximizing_color, opponent(current_color), debug, indent + 1)

    best_move = None

    if current_color == maximizing_color:
        value = float('-inf')
        for move in legal_moves:
            if debug:
                print("  " * indent + f"Max considering move {chr(ord('A')+move[1])}{move[0]+1}")
            new_board = copy.deepcopy(board)
            make_move(new_board, current_color, move[0], move[1])
            eval_score, _ = alphabeta(new_board, depth - 1, alpha, beta, maximizing_color, opponent(current_color), debug, indent + 1)
            if debug:
                print("  " * indent + f"-> Move {chr(ord('A')+move[1])}{move[0]+1} resulted in score: {eval_score}")
            if eval_score > value:
                value, best_move = eval_score, move
            alpha = max(alpha, value)
            if beta <= alpha:
                if debug:
                    print("  " * indent + "-> PRUNED remaining branches.")
                break
        return value, best_move
    else:
        value = float('inf')
        for move in legal_moves:
            if debug:
                print("  " * indent + f"Min considering move {chr(ord('A')+move[1])}{move[0]+1}")
            new_board = copy.deepcopy(board)
            make_move(new_board, current_color, move[0], move[1])
            eval_score, _ = alphabeta(new_board, depth - 1, alpha, beta, maximizing_color, opponent(current_color), debug, indent + 1)
            if debug:
                print("  " * indent + f"-> Move {chr(ord('A')+move[1])}{move[0]+1} resulted in score: {eval_score}")
            if eval_score < value:
                value, best_move = eval_score, move
            beta = min(beta, value)
            if beta <= alpha:
                if debug:
                    print("  " * indent + "-> PRUNED remaining branches.")
                break
        return value, best_move


# Wrapper
def ai_move(board, color, depth=3, use_alphabeta=False, debug=False):
    """Perform AI move, print debug trace if enabled."""
    global nodes_explored
    nodes_explored = 0

    if use_alphabeta:
        score, move = alphabeta(board, depth, float('-inf'), float('inf'), color, color, debug)
    else:
        score, move = minimax(board, depth, color, color, debug)

    if move:
        make_move(board, color, move[0], move[1])
        move_notation = f"{chr(ord('A')+move[1])}{move[0]+1}"
        print(f"\nAI's move {move_notation} resulted in final score: {score}")
        print(f"AI examined {nodes_explored} states.")
        print("=" * 60)
    else:
        print(f"{color} AI has no valid moves — passing turn.")

    return opponent(color)
