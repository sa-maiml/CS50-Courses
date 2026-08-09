import csv
import re
import os

account = {}


def main():
    print("Sign-up")
    get_username()
    get_gmail()
    get_password()

    # Check if file exists to write header if needed
    file_exists = os.path.isfile("signups.csv")

    with open("signups.csv", "a", newline='') as file:
        writer = csv.DictWriter(
            file, fieldnames=["username", "gmail", "password"])
        if not file_exists:
            writer.writeheader()
        writer.writerow(account)
    print("Account created successfully!")


def get_username():
    while True:
        is_duplicate = False  # RESET every time the loop runs!
        username = input("Username: ").strip()

        if re.search(r"^[a-z0-9-_!]{3,20}$", username, re.IGNORECASE):
            try:
                with open("signups.csv", "r") as file:
                    reader = csv.DictReader(file)
                    for row in reader:
                        if username.lower() == row["username"].lower():
                            is_duplicate = True
                            print("Username is already taken. Please pick another.")
                            break
            except FileNotFoundError:
                pass  # No file means no duplicates!

            if not is_duplicate:
                account["username"] = username
                break
        else:
            print("Invalid username. Use 3-20 chars (letters, numbers, -, _, !)")


def get_gmail():
    while True:
        is_duplicate = False  # RESET every time the loop runs!
        gmail = input("Gmail: ").strip()

        if re.search(r"^[a-z0-9-_!]{3,20}$", gmail, re.IGNORECASE):
            try:
                with open("signups.csv", "r") as file:
                    reader = csv.DictReader(file)
                    for row in reader:
                        if gmail.lower() == row["gmail"].lower():
                            is_duplicate = True
                            print("Gmail is already registered!")
                            break
            except FileNotFoundError:
                pass  # No file means no duplicates!

            if not is_duplicate:
                account["username"] = gmail
                break
        else:
            print("Invalid Gmail.")


def get_password():

    while True:

        password = input("Password: ")

        if re.search(r"^[a-z0-9_\-!$%&/\.]{8,}$", password, re.IGNORECASE):

            account["password"] = password

            break

        else:

            print("Password must have at least 8 characters.")


if __name__ == "__main__":
    main()
