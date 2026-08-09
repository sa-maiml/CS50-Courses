import numpy as np


class Node:

    def __init__(self, state, parent, action, path_cost):
        self.state = state
        self.parent = parent
        self.action = action
        self.path_cost = path_cost


class Maze:

    def __init__(self):
        self.grid = np.array([
            ["S", " ", " ", " ", " ", " ", " "],
            [" ", "#", "#", "#", "#", "#", " "],
            [" ", "#", " ", " ", " ", " ", " "],
            [" ", "#", " ", "#", "#", "#", "#"],
            [" ", " ", " ", " ", " ", " ", " "],
            ["#", "#", "#", "#", "#", "#", " "],
            [" ", " ", " ", " ", " ", " ", "G"]
        ])

        self.start = (0, 0)
        self.goal = (6, 6)

    def heuristic(self, state):
        # state = (r, c) & self.goal = (6, 6)
        return abs(state[0] - self.goal[0]) + abs(state[1] - self.goal[1])

    def actions(self, state):
        row, col = state

        candidates = [("UP", (row-1, col)),
                      ("DOWN", (row+1, col)),
                      ("LEFT", (row, col-1)),
                      ("RIGHT", (row, col+1))]

        actions_possible = list()

        # Check if the candidate action is possible by checking
        # 1. if the action is out of the grid and
        # 2. if the action lands the AI in a wall (#)
        for action in candidates:
            act = action[1]
            for _action in candidates:
                if 0 <= act[0] < self.grid.shape[0] and 0 <= act[1] < self.grid.shape[1]:
                    if self.grid[act] != "#":
                        actions_possible.append(_action)
        return actions_possible

    def solve(self):
        # TODO: Create a frontier and explored-set
        # NOTE: When picking the node in the frontier, sort the frontier from lowest total until highest and then pop
        start_node = Node(self.start, None, None, 0)
        frontier = [start_node]
        explored = set()
        # NOTE: ADD THE STATE INTO THE SET, NOT THE WHOLE NODE
        while frontier:
            frontier.sort(key=lambda node: node.path_cost +
                          self.heuristic(node.state), reverse=True)
            removed_node = frontier.pop()
            if removed_node.state == self.goal:
                path = list()
                while removed_node.parent:
                    path.append(removed_node.state)
                    removed_node = removed_node.parent
                path.reverse()
                return path
            explored.add(removed_node.state)
            for action in self.actions(removed_node.state):
                if action[1] not in explored:
                    row, col = removed_node.state
                    neighbor = Node(action[1], removed_node,
                                    action[0], removed_node.path_cost+1)
                    frontier.append(neighbor)


def main():

    # Instanciate the maze
    maze = Maze()
    print("Maze to solve:")
    print(maze.grid)

    path = maze.solve()
    print("Solving...")

    if not path:
        print("There is no solution to this maze.")
    else:
        print(f"Success! The AI solved the Maze in {len(path)} steps:")
        print(path)
        path.remove(maze.goal)
        for i in path:
            maze.grid[i] = "*"
        print(maze.grid)


if __name__ == "__main__":
    main()
