import numpy as np


class Board:

    def __init__(self):
        self.board = np.array([["X", "O", "X"],
                               [" ", " ", "O"],
                               [" ", " ", " "]])

    def player(self, state):
        amount_x = 0
        amount_o = 0
        for row in state:
            x_amount = np.count_nonzero(state == "X")
            o_amount = np.count_nonzero(state == "O")
            amount_x += x_amount
            amount_o += o_amount
        if amount_x == amount_o:
            return "X"
        else:
            return "O"

    def actions(self, state):
        possible_moves = set()
        for row in range(3):
            for col in range(3):
                if state[row, col] == " ":
                    possible_moves.add((row, col))
        return possible_moves

    def result(self, state, action):  # action is a tuple of coords like (0, 1)
        turn = self.player(state)
        imaginary_board = state.copy()
        imaginary_board[action] = turn
        return imaginary_board

    def terminal(self, state):
        # For rows
        for row in range(3):  # where state is the entire board
            if state[row, 0] == state[row, 1] == state[row, 2] and state[row, 0] != " ":
                winner = state[row, 0]
                return winner
        # For columns
        for col in range(3):
            if state[0, col] == state[1, col] == state[2, col] and state[0, col] != " ":
                winner = state[0, col]
                return winner
        # For diagonals
        # diagonal 1
        if state[0, 0] == state[1, 1] == state[2, 2] and state[0, 0] != " ":
            winner = state[0, 0]
            return winner
        # diagonal 2
        if state[0, 2] == state[1, 1] == state[2, 0] and state[0, 2] != " ":
            winner = state[0, 2]
            return winner

        if " " not in state:
            return None

        return False

    def utility(self, state):
        if self.terminal(state) == "X":
            return 1
        elif self.terminal(state) == "O":
            return -1
        else:
            return 0

    # NOTE: MINIMAX

    def max_value(self, state):
        res = self.terminal(state)
        if res is not False:
            return self.utility(state)

        v = -100

        for action in self.actions(state):
            future_board = self.result(state, action)
            v = max(v, self.min_value(future_board))
        return v

    def min_value(self, state):
        res = self.terminal(state)
        if res is not False:
            return self.utility(state)

        v = +100

        for action in self.actions(state):
            future_board = self.result(state, action)
            v = min(v, self.max_value(future_board))
        return v

    def minimax(self, state):  # Brain work

        # Check which player is on the turn
        player = self.player(state)

        # Variables to keep track of
        best_move = None
        if player == "X":
            best_score = -100
        else:
            best_score = 100

        # Actual gameplay
        for action in self.actions(state):
            future_score = self.min_value(self.result(state, action))
            if player == "X" and future_score > best_score:
                best_move = action
            elif player == "O" and future_score < best_score:
                best_move = action
        return best_move


def main():

    # Instanciate the board
    board = Board()

    print(board.board)
    print("Playing...")
    # Keep the game running until it is over
    while not board.terminal(board.board):
        best_move = board.minimax(board.board)
        board.board = board.result(board.board, best_move)
        print(board.board)

    print(board.board)
    if board.utility(board.board) == 1:
        winner = "X"
    elif board.utility(board.board) == -1:
        winner = "O"
    else:
        winner = None

    print(f"Winner: {winner}")


if __name__ == "__main__":
    main()
