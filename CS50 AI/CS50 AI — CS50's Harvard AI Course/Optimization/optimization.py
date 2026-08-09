import random
import math


class Space:

    def __init__(self, height, width, houses, hospitals):
        self.height = height
        self.width = width
        self.houses = houses
        self.hospitals = hospitals

        self.grid = [["_" for col in range(width)] for row in range(height)]

        h = range(houses)
        for _ in h:
            result = False
            while not result:
                row = random.randint(0, height - 1)
                col = random.randint(0, width - 1)
                if self.grid[row][col] != "H" and self.grid[row][col] != "X":
                    self.grid[row][col] = "H"
                    result = True

        h = range(hospitals)
        for _ in h:
            result = False
            while not result:
                row = random.randint(0, height - 1)
                col = random.randint(0, width - 1)
                if self.grid[row][col] != "H" and self.grid[row][col] != "X":
                    self.grid[row][col] = "X"
                    result = True

    def __repr__(self):
        rows = []
        for row in self.grid:
            rows.append("|".join(row))
        return "\n".join(rows)

    def get_hospitals(self):
        hospital_coords = list()
        for row in range(self.height):
            for col in range(self.width):
                if self.grid[row][col] == "X":
                    hospital_coords.append((row, col))
        return hospital_coords

    def get_houses(self):
        houses_coords = list()
        for row in range(self.height):
            for col in range(self.width):
                if self.grid[row][col] == "H":
                    houses_coords.append((row, col))
        return houses_coords

    def actions(self):
        actions = list()
        for h in self.get_hospitals():
            row, col = h

            candidates = [("UP", (row-1, col)),
                          ("DOWN", (row+1, col)),
                          ("LEFT", (row, col-1)),
                          ("RIGHT", (row, col+1))]

            actions_possible = [h]

            for action in candidates:
                act = action[1]
                if 0 <= act[0] < self.height and 0 <= act[1] < self.width:
                    if self.grid[act[0]][act[1]] != "X" and self.grid[act[0]][act[1]] != "H":
                        actions_possible.append(action)

            actions.append(actions_possible)

        return actions

    def get_cost(self):
        houses = self.get_houses()  # coords of houses like [2, 2]
        hospitals = self.get_hospitals()  # coords of hospitals like [3, 3]

        score = 0
        for house in houses:
            nearest = list()
            for hospital in hospitals:
                row1, col1 = house
                row2, col2 = hospital

                manhattan_distance = abs(row1 - row2) + abs(col1 - col2)

                nearest.append((hospital, manhattan_distance))

            nearest = min(nearest, key=lambda x: x[1])
            score = score + nearest[1]

        return score


def hill_climb(space):
    current = space.get_cost()

    while True:
        best_cost = current
        best_action = None  # (hospital_coord, new_coord)

        for hospital in space.actions():
            # first element is the hospital's current position
            h_coord = hospital[0]
            for action in hospital[1:]:  # rest are possible moves
                # temporarily make the move
                space.grid[action[1][0]][action[1][1]] = "X"
                space.grid[h_coord[0]][h_coord[1]] = "_"
                # calculate new cost
                new_cost = space.get_cost()
                # if better, record it
                if new_cost < best_cost:
                    best_action = (h_coord, (action[1][0], action[1][1]))
                # undo the move
                space.grid[action[1][0]][action[1][1]] = "_"
                space.grid[h_coord[0]][h_coord[1]] = "X"

        if not best_action:
            print("We're at the peak:")
            print(space)
            print(f"New Cost: {best_cost}")
            return space  # we're at the peak

        # apply the best action found
        space.grid[best_action[1][0]][best_action[1][1]] = "X"
        space.grid[best_action[0][0]][best_action[0][1]] = "_"
        current = space.get_cost()
        print(space)
        print("-" * 30)


def temperature(t, m):
    # t: current turn; m: max amount of turns
    T = 1 - (t/m)
    return T


def simulated_annealing(problem, max):
    current = problem.get_cost()

    for t in range(max):
        T = temperature(t, max)
        # Pick a random hospital's moves
        hospital_moves = random.choice(problem.actions())
        h_coord = hospital_moves[0]  # current hospital position
        action = random.choice(hospital_moves[1:])  # random move
        new_coord = action[1]  # new position

        # Make the move
        problem.grid[new_coord[0]][new_coord[1]] = "X"
        problem.grid[h_coord[0]][h_coord[1]] = "_"

        # Calculate new cost
        new_cost = problem.get_cost()

        # Undo the move
        problem.grid[new_coord[0]][new_coord[1]] = "_"
        problem.grid[h_coord[0]][h_coord[1]] = "X"
        neighbor = new_cost
        E = problem.get_cost() - neighbor
        if E > 0:
            problem.grid[new_coord[0]][new_coord[1]] = "X"
            problem.grid[h_coord[0]][h_coord[1]] = "_"
            current = neighbor
        else:
            probability = e_power_x(E/T)
            if random.random() <= probability:
                problem.grid[new_coord[0]][new_coord[1]] = "X"
                problem.grid[h_coord[0]][h_coord[1]] = "_"
                current = neighbor
    print(problem)
    return current


def e_power_x(x):
    """
    Calculate e raised to the power of x.
    Handles invalid inputs gracefully.
    """
    try:
        # Ensure x is a number
        if not isinstance(x, (int, float)):
            raise TypeError("Input must be an integer or float.")

        result = math.exp(x)  # e^x
        return result
    except OverflowError:
        # This happens if x is too large
        return float('inf')
    except Exception as e:
        return f"Error: {e}"


def main():
    space = Space(8, 8, 4, 2)
    print(space)
    print(f"Houses: {space.get_houses()}")
    print(f"Hospitals: {space.get_hospitals()}")
    print(f"Actions: {space.actions()}")
    print(f"Cost: {space.get_cost()}")
    print("-" * 30)
    print(simulated_annealing(space, 10))


if __name__ == "__main__":
    main()
