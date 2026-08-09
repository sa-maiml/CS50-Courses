import re
import csv
import os


class Account():
    def __init__(self, username, gmail, password):
        self.username = username
        self.gmail = gmail
        self.password = password

    def __str__(self):
        print([self.username, self.gmail, self.password])


def account_information():
    print("Signup")
    is_duplicate_gmail = False
    is_duplicate_username = False
    while True:
        username = input("Username: ")
        if not re.search(r"^[a-z0-9-_!]{3, 20}$", username, re.IGNORECASE):
            print("Invalid username.")
            continue
        with open("Accounts.csv") as file:
            reader = csv.DictReader(file)
            for row in file:
                if row["username"] == username:
                    is_duplicate_username = True
        if is_duplicate_username:
            continue
        else:
            break
    while True:
        gmail = input("Gmail: ")
        if not re.search(r"^[a-z0-9-_!\.]+@gmail\.com$", gmail, re.IGNORECASE):
            print("Invalid Gmail.")
            continue
        with open("Accounts.csv") as file:
            reader = csv.DictReader(file)
            for row in file:
                if row["gmail"] == gmail:
                    is_duplicate_gmail = True
        if is_duplicate_gmail:
            print("Gmail is already registered.")
            print("Log in?")
            print("1. yes")
            print("2. no")
            print("Please pick an option.")
            choice = input("Choice: ")
            if choice == "1":
                os.system("python login2.py")
            elif choice == "2":
                continue
            else:
                print("Please pick either '1' or '2'.")
        password = input("Password: ")
        if not re.search(r"^[a-z0-9-_!$#%&/\.]{8,}$", password, re.IGNORECASE):
            print("Invalid password")
        if (re.search(r"^[a-z0-9-_!]{3, 20}$", username, re.IGNORECASE) and
            re.search(r"^[a-z0-9-_!\.]+@gmail\.com$", gmail, re.IGNORECASE) and
                re.search(r"^[a-z0-9-_!$#%&/\.]{8,}$", password, re.IGNORECASE)):
            username = Account(username, gmail, password)
            if username:
                with open("Accounts.csv", "a") as file:
                    writer = csv.writer(file)
                    writer.writerow(username)
