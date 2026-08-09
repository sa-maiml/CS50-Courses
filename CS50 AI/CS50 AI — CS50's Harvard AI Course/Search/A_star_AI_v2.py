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
            [0, 0, 0, 0, 0],
            [0, 1, 1, 1, 0],
            [0, 1, 0, 0, 0],
            [0, 1, 1, 1, 1],
            [0, 0, 0, 0, 0]
        ], object)
        self.start = (0, 0)
        self.goal = (4, 4)

    def heuristic(self, state):
        return abs(state[0]-self.goal[0]) + abs(state[1]-self.goal[1])

    def actions(self, state):
        row, col = state

        candidates = [("UP", (row-1, col)),
                      ("DOWN", (row+1, col)),
                      ("LEFT", (row, col-1)),
                      ("RIGHT", (row, col+1))]

        # TODO: 1. Check if action is within shape of grid
        #       2. Check if action lands in wall

        actions_possible = list()

        for action in candidates:  # action = e.g("UP", (row-1, col))
            act = action[1]  # where action[1] = e.g.(row-1, col)
            if 0 <= act[0] < self.grid.shape[0] and 0 <= act[1] < self.grid.shape[1]:
                if self.grid[act[0], act[1]] != "1":
                    actions_possible.append(action)

        return actions_possible

    # TODO: Solve function
    def solve(self):
        # TODO: 1. Create frontier --> list with start_node
        #       2. Create explored --> set
        #       3. Create start_node (DO THIS FIRST!!)

        # NOTE how to do while loop:
        #      1. Sort frontier by the total cost
        #      2. Pop the node with least total cost
        #      3. Check if removed_node.state == self.goal.state
        #      4. Add removed_node to explored
        #      5. Append neighbors of removed_node by creating the nodes of the neighbors and appending them to the frontier

        start_node = Node(self.start, None, None, 0)
        frontier = [start_node]
        explored = set()

        while frontier:
            frontier.sort(key=lambda node: node.path_cost +
                          self.heuristic(node.state), reverse=True)
            removed_node = frontier.pop()
            if removed_node.state == self.goal:
                path = list()
                path.append(removed_node.state)
                while removed_node.parent:
                    removed_node = removed_node.parent
                    path.append(removed_node.state)

                path.reverse()
                return path
            if removed_node.state not in explored:
                explored.add(removed_node.state)
            # --> returns actions_possible which is a list containing actions
            for action in self.actions(removed_node.state):
                row, col = removed_node.state
                neighbor = Node(action[1], removed_node,
                                action[0], removed_node.path_cost+1)
                frontier.append(neighbor)


def main():
    # 1. Instanciate the maze
    maze = Maze()
    # 2. Call the solve function
    path = maze.solve()
    # 3. Handle the output
    if not path:
        print("The AI couldn't find a way out. Either the AI is stuck or there is no solution.")
    else:
        print(f"Success! The AI found a solution in {len(path)} steps:")
        print(path)
        path.remove(maze.start)
        path.remove(maze.goal)
        for coord in path:
            maze.grid[coord[0]][coord[1]] = "*"
        print(maze.grid)


if __name__ == "__main__":
    main()
