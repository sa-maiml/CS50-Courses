import csv
import re
import os
import sys


class Accounts:

    hud_status = False

    def __init__(self, full_name, password):
        self.full_name = full_name
        self.password = password

    @classmethod
    def signup(cls):
        global hud_status
        while True:
            User_said_no = False
            print("-" * 50)
            print("Signup")
            while True:
                first_name = get_valid_input(
                    "First Name: ", r"^[a-z]{3,}$", "You must type in your real name.")
                if first_name == None:
                    hud_status = True
                    return
                break
            while True:
                last_name = get_valid_input(
                    "Last Name: ", r"^[a-z]{3,}$", "You must type in your real name.")
                if last_name == None:
                    hud_status = True
                    return
                break
            full_name = f"{first_name} {last_name}".lower()
            while True:
                password = get_valid_input(
                    "Password: ", r"^[a-z0-9_\-\$\+!%&/()#]{8,}$", "Your password must be 8 characters long.")
                if password == None:
                    hud_status = True
                    return
                break
            with open("Accounts.csv") as file:
                reader = csv.reader(file)
                for row in reader:
                    if row and full_name == row[0]:
                        print("-" * 50)
                        if option_yes_or_no("User is already registered. Log in?"):
                            cls.login()
                            return
                        else:
                            User_said_no = True
                            break
            if User_said_no:
                continue
            # last_name --> The instance should be called after the last_name
            last_name = cls(full_name, password)
            balance = 0
            with open("Accounts.csv", "a") as file:
                writer = csv.writer(file)
                writer.writerow([full_name, password, balance])
            if option_yes_or_no("Do you want to log in now?"):
                cls.login()
                return
            else:
                hud_status = True
                return None

    @classmethod
    def login(cls):
        global hud_status
        while True:
            print("-" * 50)
            print("Login")
            first_name = input("First Name: ")
            if first_name == "return":
                hud_status = True
                return
            last_name = input("Last Name: ")
            if last_name == "return":
                hud_status = True
                return
            password = input("Password: ")
            if password == "return":
                hud_status = True
                return
            full_name = f"{first_name} {last_name}".lower()
            with open("Accounts.csv") as file:
                reader = csv.reader(file)
                for row in reader:
                    if row and full_name == row[0] and password == row[1]:
                        print("Login successful.")
                        os.system(f"python bank_gemini.py '{full_name}'")
                        sys.exit()
                print("Login failed.")
                if option_yes_or_no("Don't have an account yet? Sign up?"):
                    cls.signup()
                    return
                else:
                    continue


# ... (Keep your Accounts class exactly as it is)

def main():
    global hud_status
    initialize_csv()  # Prevent the FileNotFoundError
    hud()
    while True:
        if hud_status == True:
            hud()
        else:
            return


def initialize_csv():
    """Ensures the data storage file exists before reading from it."""
    if not os.path.exists("Accounts.csv"):
        with open("Accounts.csv", "w", newline="") as file:
            pass  # Just create an empty file

# === THE 3 TESTABLE FUNCTIONS FOR PYTEST ===


def verify_string(text, regex_pattern):
    """Function 1: Pure regex logic, no input() calls."""
    if text == "return":
        return "return"
    return bool(re.search(regex_pattern, text, re.IGNORECASE))


def parse_yes_no(choice):
    """Function 2: Pure boolean parsing logic."""
    choice = choice.strip().lower()
    if choice in ["1", "yes"]:
        return True
    elif choice in ["2", "no"]:
        return False
    return None


def format_full_name(first, last):
    """Function 3: Pure string manipulation."""
    return f"{first.strip()} {last.strip()}".lower()


# === THE ORIGINAL I/O WRAPPERS USING THE LOGIC ABOVE ===

def hud():
    print("-" * 50)
    print("Welcome to the Bank!")
    print("-" * 50)
    print("What do you want to do?")
    print("1. Signup")
    print("2. Login")
    print("Please pick one option.")
    print("-" * 50)
    print("Hint: By typing 'return' in any input field you can return one page.")
    print("-" * 50)
    while True:
        choice = choice.strip().lower() if (choice := input("Choice: ")) else ""
        if choice in ["1", "signup"]:
            Accounts.signup()
            break
        elif choice in ["2", "login"]:
            Accounts.login()
            break
        else:
            print("Please type in either option '1' or '2'.")
            print("-" * 50)


def get_valid_input(prompt, regex_pattern, output_when_invalid_input):
    while True:
        user_input = input(prompt)
        result = verify_string(user_input, regex_pattern)
        if result == "return":
            return None
        elif result is True:
            return user_input
        else:
            print(output_when_invalid_input)


def option_yes_or_no(prompt):
    print(prompt)
    print("1. yes")
    print("2. no")
    print("Please pick one option.")
    print("-" * 50)
    while True:
        user_input = input("Choice: ")
        decision = parse_yes_no(user_input)
        if decision is not None:
            return decision
        print("You must either pick option '1' or '2'.")
        print("-" * 50)


if __name__ == "__main__":
    main()
