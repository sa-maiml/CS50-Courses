import numpy as np
import time
from minimax_AI_v2 import Board

def print_board(state, show_numbers=False):
    """Prints the board. If show_numbers is True, shows 1-9 for empty spots. Otherwise shows blanks."""
    print("\n-------------")
    for i in range(3):
        row_str = "| "
        for j in range(3):
            cell = state[i, j]
            if cell == " ":
                if show_numbers:
                    num = str(i * 3 + j + 1)
                    row_str += f"{num} | "
                else:
                    row_str += "  | "
            else:
                row_str += f"{cell} | "
        print(row_str)
        print("-------------")
    print()

def get_user_move(state):
    """Prompts the user for a valid move and returns the action as a tuple."""
    while True:
        try:
            choice = input("Enter a number (1-9) to place your mark: ")
            choice = int(choice)
            if choice < 1 or choice > 9:
                print("Please enter a number between 1 and 9.")
                continue
            
            row = (choice - 1) // 3
            col = (choice - 1) % 3
            
            if state[row, col] != " ":
                print("That spot is already taken! Try another one.")
                continue
            
            return (row, col)
        except ValueError:
            print("Invalid input. Please enter a valid number.")

def play_game(mode, user_player=None):
    """
    Main game loop.
    mode: 1 for Player vs AI, 2 for AI vs AI
    user_player: "X" or "O" if mode is 1
    """
    state = np.array([[" ", " ", " "],
                      [" ", " ", " "],
                      [" ", " ", " "]])
    board = Board(state)
    
    print("Welcome! Here is the board layout:")
    print_board(state, show_numbers=True)
    
    while not board.terminal(state):
        current_player = board.player(state)
        print(f"Turn: {current_player}")
        
        if mode == 1 and current_player == user_player:
            # Human's turn
            action = get_user_move(state)
        else:
            # AI's turn
            print("AI is thinking...")
            if mode == 2:
                time.sleep(1.5) # Add delay for AI vs AI so it's watchable
            action = board.minimax(state)
            
        state = board.result(state, action)
        print_board(state)
        
    # Game over, determine winner
    utility = board.utility(state)
    if utility == 1:
        print("Winner: 'X'!")
    elif utility == -1:
        print("Winner: 'O'!")
    else:
        print("This game is a draw!")

def main():
    print("Welcome to Tic-Tac-Toe Minimax!")
    print("1. Play against AI")
    print("2. Watch AI vs AI")
    
    while True:
        mode = input("Choose a game mode (1 or 2): ")
        if mode in ["1", "2"]:
            mode = int(mode)
            break
        print("Invalid choice.")
        
    user_player = None
    if mode == 1:
        while True:
            user_player = input("Do you want to be X or O? ").upper()
            if user_player in ["X", "O"]:
                break
            print("Please choose X or O.")
            
    print("\nStarting game...")
    play_game(mode, user_player)

if __name__ == "__main__":
    main()
