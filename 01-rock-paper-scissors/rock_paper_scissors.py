# -------Winning Rules -------
# Rock defeats Scissors.
# Scissors defeats Paper.
# Paper defeats Rock.
# If both players choose the same option, the round ends in a draw.
# In this game, randint() built-in function is used for generating random integer values within the given range.

# ----- Algorithm ------
# Display the rules of the game.
# Accept the user's choice.
# Validate the input and ensure it is within the allowed options.
# Generate the computer's choice randomly.
# Compare both choices and determine the winner.
# Display the result of the round.
# Ask the user whether they want to play again.
# Repeat the game until the user chooses to exit.

import random

print("Welcome to rock-paper-scissors game!\\n")
print("Winning Rules:")
print("Rock vs paper -> Paper wins")
print("Rock vs scissor -> Rock wins")
print("Paper vs scissor -> Scissor wins\\n")

choices = ["Rock", "Paper", "Scissors"]

while True:
    print("Choose an option:")
    print("1 - Rock")
    print("2 - Paper")
    print("3 - Scissors")

    try:
        choice = int(input("Enter your choice (1-3): "))
    except ValueError:
        print("Invalid input! Please enter a number between 1 and 3.")
        continue
    while choice < 1 or choice > 3:
        choice = int(input("Please enter a valid choice (1-3): "))

    user_choice = choices[choice -1]

    print("\nUser choice is:", user_choice)
    print("Now it's computer's turn...")


    comp_choice = random.randint(1, 3)
    computer_choice = choices[comp_choice - 1]

    print("Computer choice is:", computer_choice)
    print(user_choice, "vs", computer_choice)

    if choice == comp_choice:
        print("<== It's a tie! ==>")
    elif(
        (choice == 1 and comp_choice == 3) or
        (choice == 2 and comp_choice == 1) or
        (choice == 3 and comp_choice == 2)
    ):
        print("<== User Wins! ==>")
    else:
        print("<== Computer Wins! ==>")

    while True:
        ans = input("\nDo you want to play again? (y/n): ").lower()
        if ans in ['y', 'n']:
            break
        print("Please enter Y or N.")

    if ans == 'n':
        break
    print()

print("Thanks for playing!")
