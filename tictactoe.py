"""
Tic Tac Toe Player
"""
import math
import copy

X = "X"
O = "O"
EMPTY = None


def initial_state():    
  
    return [[EMPTY, EMPTY, EMPTY],
            [EMPTY, EMPTY, EMPTY],
            [EMPTY, EMPTY, EMPTY]]


def player(board):
   
    x_count = sum(row.count(X) for row in board)
    o_count = sum(row.count(O) for row in board)

    return X if x_count == o_count else O


def actions(board):
  
    moves = set()

    for row in range(3):
        for col in range(3):
            if board[row][col] == EMPTY:
                moves.add((row, col))

    return moves


def result(board, action):
   
    row, col = action

    if board[row][col] != EMPTY:
        raise Exception("Invalid move: that cell is already taken")

    new_board = copy.deepcopy(board)
    new_board[row][col] = player(board)  # whoever's turn it currently is
    return new_board


def winner(board):
    
    lines = []

    
    for row in board:
        lines.append(row)
    
    for col in range(3):
        lines.append([board[0][col], board[1][col], board[2][col]])

    lines.append([board[0][0], board[1][1], board[2][2]])
    lines.append([board[0][2], board[1][1], board[2][0]])

    for line in lines:
        if line[0] != EMPTY and line[0] == line[1] == line[2]:
            return line[0]

    return None


def terminal(board):
    if winner(board) is not None:
        return True

    board_is_full = all(cell != EMPTY for row in board for cell in row)
    return board_is_full


def utility(board):
    win = winner(board)

    if win == X:
        return 1
    elif win == O:
        return -1
    else:
        return 0


def minimax(board):
    if terminal(board):
        return None

    current_player = player(board)

    if current_player == X:
        _, move = best_max_move(board, -float("inf"), float("inf"))
    else:
        _, move = best_min_move(board, -float("inf"), float("inf"))

    return move


def best_max_move(board, alpha, beta):
  
    if terminal(board):
        return utility(board), None

    best_score = -float("inf")
    best_move = None

    for move in actions(board):
        new_board = result(board, move)
        score, _ = best_min_move(new_board, alpha, beta)

        if score > best_score:
            best_score = score
            best_move = move

        alpha = max(alpha, best_score)
        if alpha >= beta:
            break  # O would never let the game reach this branch

    return best_score, best_move


def best_min_move(board, alpha, beta):
    """
    Helper for O (the minimizing player).
    Same idea as best_max_move, but O wants the LOWEST score.
    """
    if terminal(board):
        return utility(board), None

    best_score = float("inf")
    best_move = None

    for move in actions(board):
        new_board = result(board, move)
        score, _ = best_max_move(new_board, alpha, beta)

        if score < best_score:
            best_score = score
            best_move = move

        beta = min(beta, best_score)
        if alpha >= beta:
            break  # X would never let the game reach this branch

    return best_score, best_move


'''
FUNCTION Minimax(board):
    IF board is terminal THEN
        RETURN None

    alpha ← -infinity     // best value Maximizer can guarantee so far
    beta  ← +infinity     // best value Minimizer can guarantee so far

    IF current player is X (Maximizer) THEN
        RETURN second element of MaxValue(board, alpha, beta)   // the move
    ELSE
        RETURN second element of MinValue(board, alpha, beta)   // the move


FUNCTION MaxValue(board, alpha, beta):
    IF board is terminal THEN
        RETURN (Utility(board), None)

    bestValue ← -infinity
    bestMove  ← None

    FOR EACH action IN Actions(board):
        (value, _) ← MinValue(Result(board, action), alpha, beta)
        alpha ← max(alpha, value)

        IF value > bestValue THEN
            bestValue ← value
            bestMove  ← action

        IF alpha >= beta THEN     // beta cut-off (prune remaining branches)
            BREAK

    RETURN (bestValue, bestMove)


FUNCTION MinValue(board, alpha, beta):
    IF board is terminal THEN
        RETURN (Utility(board), None)

    bestValue ← +infinity
    bestMove  ← None

    FOR EACH action IN Actions(board):
        (value, _) ← MaxValue(Result(board, action), alpha, beta)
        beta ← min(beta, value)

        IF value < bestValue THEN
            bestValue ← value
            bestMove  ← action

        IF alpha >= beta THEN     // alpha cut-off (prune remaining branches)
            BREAK

    RETURN (bestValue, bestMove)
'''