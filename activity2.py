import random

while True:
    user_action = input("Enter a choice (Rock PAPIER scissors):    ")
    possible_actions  =  ["Rock", "PAPIER","scissors"]

    computer_action = random.choice(possible_actions)
    print(f"\nYOU CHOSE {user_action}, computer CHOSE
        {computer_action}.\n")
    is user_action == computer_action:
        print(f"Both players selected {user_action}. It's a tie!")
    elif user_action == "Rock":
        if computer_action == "scissors":
             print("Rock smaches scissors! You WINNER WINNER CHICKEN DINNER")
        else:
             print("PAPIER Covers  YOU WINNER WINNER CHICKEN DINNER!")
    elif user__action == "papier":
         if computer_action == "rock":
            print("Papier covers rock!