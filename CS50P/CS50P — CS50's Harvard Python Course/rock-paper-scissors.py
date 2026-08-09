import random

options = ["rock", "paper", "scissors"]
wins = 0
fails = 0

# Welcome user
print("Hello there!\nWelcome to the game of rock-paper-scissors against the computer.")
# Ask user for their choice
while True:
    if fails == 10 or wins == 10:
        if fails == 10:
            print("You lost!")
            print(f"{wins} - {fails}")
            break
        else:
            print(f"{wins} - {fails}")
            break
    opponent_choice = random.choice(["rock", "paper", "scissors"])
    user_choice = input("Rock, paper or scissors? ").strip().lower()
    if user_choice not in options:
        print("Not a valid option!")
    else:
        print(f"Computer's choice: {opponent_choice}")
        if user_choice == opponent_choice:
            print(f"{wins} - {fails}")
        elif user_choice == "rock" and opponent_choice == "paper":
            fails += 1
            print(f"{wins} - {fails}")
        elif user_choice == "rock" and opponent_choice == "scissors":
            wins += 1
            print(f"{wins} - {fails}")
        elif user_choice == "paper" and opponent_choice == "rock":
            wins += 1
            print(f"{wins} - {fails}")
        elif user_choice == "paper" and opponent_choice == "scissors":
            fails += 1
            print(f"{wins} - {fails}")
        elif user_choice == "scissors" and opponent_choice == "rock":
            fails += 1
            print(f"{wins} - {fails}")
        elif user_choice == "scissors" and opponent_choice == "paper":
            wins += 1
            print(f"{wins} - {fails}")
