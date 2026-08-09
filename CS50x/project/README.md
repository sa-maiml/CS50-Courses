# Tic-Tac-Toe in the CLI

#### Video Demo: https://youtu.be/7aUHF2P0E1U

#### Description:

This project is a fully functioning, terminal-based Tic-Tac-Toe game powered by the Minimax algorithm. It was built as a final project for CS50x. The overarching goal of this project was not just to create another simple game, but rather to delve into the fascinating world of artificial intelligence and game theory by creating an absolutely unbeatable AI opponent. By packaging this advanced logical core into a clean, modular, and highly user-friendly terminal application, this project demonstrates a strong understanding of Python programming, data structures, modular software architecture, and algorithm design.

At the very heart of this project lies the Minimax algorithm, a recursive approach widely used in decision theory, game theory, and artificial intelligence for minimizing the possible loss in a worst-case scenario. When dealing with a two-player, zero-sum game with perfect information like Tic-Tac-Toe, the Minimax algorithm guarantees that the AI will never lose. If the human player makes a mistake, the AI will seize the opportunity and win the game. If the human player plays perfectly, the algorithm ensures that the game ends in a draw. It is mathematically impossible to beat the AI in this implementation.

## Deep Dive: The Minimax Algorithm

To truly understand how this project works, one must understand how the AI "thinks." When it is the AI's turn to make a move, it does not use simple heuristics or hardcoded if-statements (such as "if the center is open, take it"). Instead, it simulates every single possible future state of the game board.

The algorithm treats the current board as the "root" of a massive game tree. It generates all possible immediate moves, and then for each of those moves, it generates all possible responses by the opponent, continuing this process until it reaches a terminal state (a win, a loss, or a draw).

Once a terminal state is reached, the `utility()` function kicks in. It assigns a score to that final board state:

- A score of `1` if the AI wins.
- A score of `-1` if the human wins.
- A score of `0` for a draw.

The `max_value()` and `min_value()` functions then pass these scores back up the game tree. The AI, acting as the "maximizing" player, will always choose the branch that leads to the highest possible score. It assumes that the human opponent, acting as the "minimizing" player, will always choose the branch that leads to the lowest possible score. By alternating between maximizing and minimizing at each depth level of the tree, the AI perfectly anticipates the human's best possible responses and chooses its current move accordingly.

While Tic-Tac-Toe has a relatively small state space (with roughly 255,168 possible game trees), this exact same concept is foundational for building engines that play more complex games like Checkers and Chess.

## Project Structure and Architecture

The project has been intentionally divided into two separate, specialized files. This modular design adheres to standard software engineering best practices, specifically the principle of separation of concerns. By decoupling the game's internal logic from its visual representation, the codebase becomes significantly easier to read, test, and maintain.

### 1. `minimax_AI_v2.py`

This file serves as the intellectual core of the project. It contains the `Board` class and houses all of the logic necessary for the Minimax algorithm to function independently.

- It represents the game state using a 3x3 `numpy` two-dimensional array.
- It includes essential helper methods like `player()` to determine whose turn it is, `actions()` to return a list of all currently available empty spots, and `terminal()` to constantly check the board for win/draw conditions across all rows, columns, and diagonals.
- The `minimax()`, `max_value()`, and `min_value()` functions recursively simulate the game tree as described above to determine the mathematically optimal move for the active player.
- By extracting this strictly into its own file, the AI logic acts as a highly reusable module. In the future, this exact same logic could be easily plugged into a graphical web application or a Pygame desktop application without needing a single line of modification.

### 2. `project.py`

This is the primary executable script that the user interacts with. It acts as the controller, handling all user input, managing the game loop, and updating the terminal interface.

- It imports the `Board` class from `minimax_AI_v2.py` to instantiate the game state.
- **Friendly UI:** The `print_board()` function renders the Tic-Tac-Toe grid. A major usability improvement was implemented here: during the initial board display, empty spots are populated with the numbers 1 through 9. This design choice was made to make it extremely easy for a user playing in a terminal to select a spot without having to figure out and type zero-indexed row and column coordinates. For instance, they simply type `5` to place their mark perfectly in the center. To keep the interface clean, these numbers disappear once the game begins, showing only the played marks and empty spaces.
- **Game Modes:** The `play_game()` function supports two distinct operational modes:
  - **Player vs AI:** The human chooses to play as either 'X' or 'O' and actively battles the algorithm.
  - **AI vs AI:** The user can sit back and watch the AI play a perfectly optimized game against itself. An artificial delay using the `time.sleep()` function was added between moves in this mode so the user can comfortably observe the decision-making process in real time, rather than having the game compute and finish instantly.

## Justification of Design Choices

During the development lifecycle of this project, several critical design choices were evaluated and made:

- **Numpy Arrays over Standard Lists:** The `numpy` library was explicitly chosen over standard nested Python lists for maintaining the game board state. This made it significantly easier to check for terminal states (wins/draws) by efficiently slicing rows, columns, and extracting diagonals using numpy's highly optimized built-in functions. It drastically reduced the amount of boilerplate code needed for win validation.
- **Terminal UI vs Graphical UI:** While implementing Pygame or a web framework was heavily considered, keeping the project constrained to a terminal-based interface with clear numerical mappings kept the project lightweight and focused primarily on the power and complexity of the Minimax algorithm itself. The numbered grid proved to be a highly effective, intuitive, and extremely fast user experience for terminal users.
- **Modularization Strategy:** In early iterations of this project, the game execution loop, the user input validation, and the complex AI logic were all tangled together within a single script. They were deliberately refactored into the current two-file system (`project.py` and `minimax_AI_v2.py`). This prevents the main file from becoming bloated and disorganized, making debugging much simpler.

In conclusion, this final project served as a fantastic deep dive into fundamental artificial intelligence concepts, recursive search algorithms, data structures, and the importance of structuring a multi-file Python program. It successfully bridges the gap between complex backend logic and a friendly, accessible user interface.
