import csv
import os
import sys


def login():
    print("Login")
    while True:
        username = input("Username: ")
        gmail = input("Gmail: ")
        password = input("Password: ")

        found = False  # Start by assuming we haven't found the user

        with open("signups.csv") as file:
            reader = csv.DictReader(file)
            for row in reader:
                if (row["username"] == username and
                    row["gmail"] == gmail and
                        row["password"] == password):
                    print("Login successful!")
                    found = True
                    break  # Exit the 'for' loop, we found them!

        if found:
            sys.exit()  # Or return to main menu
        else:
            # ONLY runs if we checked every single row and found nothing
            print("Login failed!")
            print("Don't have an account yet? Sign up?")
            print("1. yes")
            print("2. no")

            while True:
                choice = input("Option: ")
                if choice == "1":  # Comparing as strings is easier!
                    os.system("python signup.py")
                    return  # Exit the function to go to signup
                elif choice == "2":
                    sys.exit()
                else:
                    print("Please type in either '1' or '2'.")
