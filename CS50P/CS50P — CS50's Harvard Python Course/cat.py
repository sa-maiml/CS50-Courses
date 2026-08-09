import sys


def main():
    greet_user("the cat simulator")
    while True:
        meows = amount_meows()
        if meows != 0:
            for _ in range(meows):
                print("Meow!")
        else:
            print("The cat stayed silent.")
        while True:
            print("Try again?")
            print("1. yes")
            print("2. no")
            try_again = input("Pick one number: ")
            try:
                try_again = int(try_again)
            except ValueError:
                print("Please pick one number.")
            else:
                if try_again == 1:
                    break
                elif try_again == 2:
                    print("Bye!")
                    sys.exit()
                else:
                    print("Please pick number 1 or 2.")


def amount_meows():
    while True:
        try:
            choice = int(input("How many times do you want the cat to meow? "))
        except ValueError:
            print("Please type in a number.")
        else:
            if choice < 0:
                print("The number must be positive.")
            else:
                return choice


def greet_user(to):
    print(f"Hello there! Welcome to {to}.")


main()
