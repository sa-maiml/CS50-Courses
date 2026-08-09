import sys
import os
import csv
# Assuming 'option' is imported correctly from your functions.py
from functions import option


class User:
    def __init__(self, user_name):
        self.user_name = user_name
        # We call the standalone balance function here to 'birth' the user with money
        self.balance = int(get_balance_from_csv(user_name))

    def withdraw(self):
        print("-" * 50)
        amount = input("Amount to Withdraw (or 'return'): ")
        if amount == "return":
            return

        try:
            amount = int(amount)
            if 0 < amount <= self.balance:
                self.balance -= amount
                self.update_csv()
                print(f"Withdrawal successful! New balance: {self.balance}")
            else:
                print("Invalid amount or insufficient funds.")
        except ValueError:
            print("Please enter a valid number.")

    def deposit(self):
        print("-" * 50)
        amount = input("Amount to Deposit (or 'return'): ")
        if amount == "return":
            return

        try:
            amount = int(amount)
            if 0 < amount <= 1000:
                self.balance += amount
                self.update_csv()
                print(f"Deposit successful! New balance: {self.balance}")
            else:
                print("Deposit must be between 1 and 1000.")
        except ValueError:
            print("Please enter a valid number.")

    def update_csv(self):
        """Helper to save the new balance back to the file"""
        rows = []
        with open("Accounts.csv", "r") as file:
            reader = list(csv.reader(file))
            for row in reader:
                if row and self.user_name == row[0]:
                    row[2] = str(self.balance)
                rows.append(row)

        with open("Accounts.csv", "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerows(rows)

    def logout(self):
        print("Logging out...")
        # Note: Ensure signup_and_login.py exists in the same folder
        os.system("python signup_and_login.py")
        sys.exit()


class Menu:
    @staticmethod
    def hud(user):
        """Displays the UI for the specific user object"""
        while True:
            user_name_formatted = user.user_name.title()
            print("\n" + "-" * 50)
            print(f"WELCOME TO YOUR VAULT, {user_name_formatted}!")
            print("-" * 50)
            print(f"Current Balance: {user.balance}")
            print("-" * 50)

            # Using your 'option' function logic
            choice = option("What do you want to do?", {
                "Withdraw": user.withdraw,
                "Deposit": user.deposit,
                "Log out": user.logout
            })

            # If the user chose an option, it runs.
            # If you want it to keep looping, we stay in the 'while True'


def get_balance_from_csv(name):
    """Standalone helper function to find balance"""
    with open("Accounts.csv", "r") as file:
        reader = csv.reader(file)
        for row in reader:
            if row and name == row[0]:
                return row[2]
    return "0"  # Default if not found


def main():
    if len(sys.argv) < 2:
        print("Please log in through the main portal!")
        sys.exit(1)

    user_name = sys.argv[1]

    # FIX: We only pass the name. The __init__ handles the rest!
    current_user = User(user_name)

    # Launch the menu
    Menu.hud(current_user)


if __name__ == "__main__":
    main()
