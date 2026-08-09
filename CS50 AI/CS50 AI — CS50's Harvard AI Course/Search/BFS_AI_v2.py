import numpy as np


class Node:

    def __init__(self, state, parent, action):
        self.state = state
        self.parent = parent
        self.action = action


class Maze:

    def __init__(self):
        self.grid = np.array([
            ["S", " ", "#", " ", " ", " "],
            ["#", " ", "#", " ", "#", " "],
            [" ", " ", " ", " ", "#", " "],
            [" ", "#", "#", "#", "#", " "],
            [" ", " ", " ", " ", " ", " "],
            ["#", "#", "#", "#", "#", "G"]
        ])

        self.start = (0, 0)
        self.goal = (5, 5)

    # TODO: Define "actions" and "solve"
    # NOTE: "Solve" needs a frontier and explored set
    def actions(self, state):
        row, col = state

        candidates = [("UP", (row-1, col)),
                      ("DOWN", (row+1, col)),
                      ("LEFT", (row, col-1)),
                      ("RIGHT", (row, col+1))]

        actions_possible = list()

        for action in candidates:
            act = action[1]
            if 0 <= row < self.grid.shape[0] and 0 <= col < self.grid.shape[1]:
                if self.grid[act] != "#":
                    actions_possible.append(action)

        return actions_possible

    def result(self, state, action):
        return action

    def solve(self):

        start_node = Node(self.start, None, None)

        frontier = [start_node]
        explored = set()
        while frontier:
            removed_node = frontier.pop()
            if removed_node.state == self.goal:
                path = list()
                while removed_node.parent is not None:
                    path.append(removed_node.state)
                    removed_node = removed_node.parent
                path.reverse()
                return path
            explored.add(removed_node)
            # list = [("UP", (row-1, col)), ...]
            actions_possible = self.actions(removed_node.state)
            for action in actions_possible:
                row, col = removed_node.state
                neighbor_node = Node(action[1], removed_node, action[0])
                frontier.append(neighbor_node)

        print("The AI couldn't find a way out.")
        return None


def main():

    maze = Maze()

    print(f"Maze to solve:\n{maze.grid}")

    path = maze.solve()
    print("Solving maze...")

    if not path:
        print("The AI couldn't find a way out. There is no solution.")
    else:
        print(f"Success! The AI found the solution in {len(path)} steps:")
        print(path)
        path.remove(maze.start)
        path.remove(maze.goal)
        for coords in path:
            maze.grid[coords] = "*"
        print(maze.grid)


if __name__ == "__main__":
    main()
