import random


def main():

    # 1. Generate 10 addition problems
    level = get_level()
    problems = list()
    solutions = list()
    score = 0

    for _ in range(10):
        x = generate_integer(level)
        y = generate_integer(level)
        problems.append(f"{x} + {y} = ")
        solutions.append(str(x + y))
    # 2. Give user 3 attempts per problem
    for n in range(10):
        attempts = 3
        while True:
            if attempts == 0:
                print(f"{problems[n]}{solutions[n]}")
                break
            user_input = input(problems[n])
    # 3. validation and case of failing a problem
            if user_input != solutions[n]:
                print("EEE")
                attempts -= 1
                continue
            elif user_input == solutions[n]:
                score += 1
                break
    # 5. Output total score at then end
    print(f"Score: {score}")
    # Side notes:
    # 4. Track total score meanwhile
    # Comments are shit, I know


def get_level():
    while True:
        try:
            level = int(input("Level: "))
        except ValueError:
            continue
        else:
            if level in (1, 2, 3):
                break
    return level


def generate_integer(level):  # level must be type of int!
    if level == 1:
        integer = random.randint(0, 9)
    elif level == 2:
        integer = random.randint(10, 99)
    elif level == 3:
        integer = random.randint(100, 999)
    return integer


if __name__ == "__main__":
    main()
