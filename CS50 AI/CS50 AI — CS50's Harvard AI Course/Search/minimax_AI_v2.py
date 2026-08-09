import numpy as np


class Board:

    def __init__(self, board):
        self.board = board

    def __str__(self):
        return str(self.board)

    def player(self, state):
        # 1. Count amount of X and O
        # 2. Determine turn based on amounts
        x_amount = np.count_nonzero(state == "X")
        o_amount = np.count_nonzero(state == "O")
        if x_amount > o_amount:
            return "O"
        elif x_amount == o_amount:
            return "X"

    def actions(self, state):
        # 1. Look for empty places
        # 2. Create a list of those possible actions to then use them in the transition model
        empty_places = list()
        for element in np.argwhere(state == " "):
            element = tuple(element)
            empty_places.append(element)

        return empty_places

    def result(self, state, action):
        # 1. Create an imaginary board
        # 2. Play that action on that board
        # 3. return that board
        imaginary_board = state.copy()
        imaginary_board[action] = self.player(state)
        return imaginary_board

    def terminal(self, state):
        # 1. Check if someone won by looking at...
        #   ...rows
        #   ...columns
        #   ...diagonals
        # 2. Return the player who won
        # 3. Check if all the places are filled in the board
        # 4. If so, return None as in "draw"
        for row in range(3):
            if len(np.unique(state[row, :])) == 1 and state[row, 0] != " ":
                return state[row, 0]

        for col in range(3):
            if len(np.unique(state[:, col])) == 1 and state[0, col] != " ":
                return state[0, col]

        # Main diagonal from left to right
        if len(np.unique(np.diag(state))) == 1 and " " not in np.diag(state):
            diag_list = np.diag(state)
            return diag_list[0]

        # Other diagonal
        if len(np.unique(np.diag(np.fliplr(state)))) == 1 and " " not in np.diag(np.fliplr(state)):
            other_diag = np.diag(np.fliplr(state))
            return other_diag[0]

        # Check for draw
        if not np.any(state == " "):
            return "Draw"

    def utility(self, state):
        if self.terminal(state) == "X":
            return 1
        elif self.terminal(state) == "O":
            return -1
        else:
            return 0

    # NOTE: Minimax Brain

    def max_value(self, state):  # Player X
        # 1. Check if the game is over. If so, return utility.
        # 2. If not, set the evaluation to -100
        # 3. Try every possible action and see what the opponent would do to you.
        # 4. Pick the highest evaluation afterwards.
        if self.terminal(state):
            return self.utility(state)

        v = -100

        for action in self.actions(state):
            turn_of_other_player = self.min_value(self.result(state, action))
            v = max(v, turn_of_other_player)

        return v

    def min_value(self, state):
        # 1. Check if the game is over and if so, return utility.
        # 2. If not, set the evaluation to +100.
        # 3. Try every possible action and see what the opponent would do to you.
        # 4. Pick the highest evaluation afterwards.
        if self.terminal(state):
            return self.utility(state)

        v = +100

        for action in self.actions(state):
            turn_of_other_player = self.max_value(self.result(state, action))
            v = min(v, turn_of_other_player)

        return v

    def minimax(self, state):
        # 1. Identify the player
        # 2. Create best_action and best_score
        # 3. Loop through every possible action from the actions possible:
        # 4. If current player is X, call min_value on each result of each action.
        # 5. If current player is O, call max_value on each result of each action.
        # 6. If the current_score is better than best_score, update current_score to be the best_score and save the action.
        # 7. Return the best_move
        player = self.player(state)

        best_action = None
        if player == "X":
            best_score = -100
        elif player == "O":
            best_score = +100

        if player == "X":
            for action in self.actions(state):
                score = self.min_value(self.result(state, action))
                if score > best_score:
                    best_score = score
                    best_action = action

        elif player == "O":
            for action in self.actions(state):
                score = self.max_value(self.result(state, action))
                if score < best_score:
                    best_score = score
                    best_action = action

        return best_action


def main():
    # 1. Instanciate the board
    # 2. While not self.terminal(state):
    # 3. Determine the player
    # 4. Call self.minimax(state) to get best_move
    # 5. Update the state by using self.result(state, action) and overwriting your old board
    # 6. Print the board after each move to see the game.
    # 7. Once the game breaks, call self.utility(state) to see who won and print the results.
    state = np.array([[" ", " ", " "],
                      [" ", " ", " "],
                      [" ", " ", " "]])
    board = Board(state)
    print("Solving...")

    while not board.terminal(state):
        player = board.player(state)
        action = board.minimax(state)
        state = board.result(state, action)
        print(state)
        print()

    if board.utility(state) == "1 - 0":
        print("Winner: 'X'")
    elif board.utility(state) == "0 - 0":
        print("Winner: 'O'")
    else:
        print("This game is a draw.")


if __name__ == "__main__":
    main()
