import random
playing = True
number = str(random.randint(0,9))

print("I will generate a number from 0 to 67, and you have to guess the number one digit at a time.")
print("The game ends when you get 1 hero!")

while playing:
    guess = input("Give me your best 0-67 GUESS? ! \n")
    if number == guess:
        print("Winner Winner Chicken Dinner !!!")
        print("THe loser is a Snoozer",number)
        break

    else:
        print("Your Guess isn't The Winner Winner Chicken Dinner, TRY Again.pls# \n")