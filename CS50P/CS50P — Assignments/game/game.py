import random


def main():

    # 1. Prompt user for level
    while True:
        try:
            n = int(input("Level: "))
        except ValueError:
            continue
        else:
            if n >= 0:
                break

    # 2. Random generation of number
    number = random.randint(1, n)

    # 3. Guessing loop
    while True:
        # 1. Ask for guess
        try:
            guess = int(input("Guess: "))
        except ValueError:
            continue
        else:
            # 2. Validate guess
            if not guess > 0:
                continue
            # 3. Give feedback
            if guess > number:
                print("Too large!")
            elif guess < number:
                print("Too small!")
            else:
                print("Just right!")
                break


if __name__ == "__main__":
    main()
