"""
Tic Tac Toe Player
"""

import math
import copy

X = "X"
O = "O"
EMPTY = None


def initial_state():
    """
    Returns starting state of the board.
    """
    return [[EMPTY, EMPTY, EMPTY],
            [EMPTY, EMPTY, EMPTY],
            [EMPTY, EMPTY, EMPTY]]


def player(board):
    """
    Returns player who has the next turn on a board.
    """
    # 1. init x and o
    # 2. count x and o
    # 3. return result
    x_count = sum(row.count(X) for row in board)
    o_count = sum(row.count(O) for row in board)

    return X if x_count == o_count else O


def actions(board):
    """
    Returns set of all possible actions (i, j) available on the board.
    """
    possible_actions = set()
    for i in range(3):
        for j in range(3):
            if board[i][j] == EMPTY:
                possible_actions.add((i, j))

    return possible_actions


def result(board, action):
    """
    Returns the board that results from making move (i, j) on the board.
    """
    # 1. copy board
    # 2. check boundaries and raise exception if needed
    # 3. return board with change
    if action is None:
        raise Exception("Action cannot be None, bro.")

    if not 0 <= action[0] < 3 or not 0 <= action[1] < 3:
        raise Exception("Action must be in the board, bro.")

    if not board[action[0]][action[1]] == EMPTY:
        raise Exception("This space is occupied, bro.")

    copy_board = copy.deepcopy(board)

    move = player(board)
    copy_board[action[0]][action[1]] = move

    return copy_board


def winner(board):
    """
    Returns the winner of the game, if there is one.
    """
    # 1. check rows
    # 2. check columns
    # 3. check diags
    # 4. return result (return None if there is none)
    for row in range(3):
        if board[row][0] == board[row][1] == board[row][2] and board[row][0] is not None:
            return board[row][0]
    for col in range(3):
        if board[0][col] is not None and board[0][col] == board[1][col] == board[2][col]:
            return board[0][col]

    if board[1][1] is not None and (board[0][0] == board[1][1] == board[2][2] or board[0][2] == board[1][1] == board[2][0]):
        return board[1][1]

    return None


def terminal(board):
    """
    Returns True if game is over, False otherwise.
    """
    if winner(board) is not None:
        return True
    elif sum(row.count(EMPTY) for row in board) == 0:
        return True

    return False


def utility(board):
    """
    Returns 1 if X has won the game, -1 if O has won, 0 otherwise.
    """
    return 1 if winner(board) == X else -1 if winner(board) == O else 0


def min_value(board):
    if terminal(board):
        return utility(board)

    v = 100

    for action in actions(board):
        opp_turn = max_value(result(board, action))
        v = min(v, opp_turn)

    return v


def max_value(board):
    if terminal(board):
        return utility(board)

    v = -100

    for action in actions(board):
        opp_turn = min_value(result(board, action))
        v = max(v, opp_turn)

    return v


def minimax(board):
    """
    Returns the optimal action for the current player on the board.
    """
    if terminal(board):
        return None

    if player(board) == X:

        best_action = None
        best_score = -100

        for action in actions(board):
            v = min_value(result(board, action))
            if v > best_score:
                best_action = action
                best_score = v

        return best_action

    elif player(board) == O:

        best_action = None
        best_score = 100

        for action in actions(board):
            v = max_value(result(board, action))
            if v < best_score:
                best_action = action
                best_score = v

        return best_action
