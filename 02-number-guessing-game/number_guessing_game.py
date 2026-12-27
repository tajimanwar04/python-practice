# Winning Rules
# Computer generates a random number between 1 and 100.
# User has a maximum of 7 attempts to guess the number.
# User wins immediately if the guess matches the randomly generated number.
# If the guess is lower than the selected number, the program displays "Too Low" and the user should try a higher number.
# If the guess is higher than the selected number, the program displays "Too High" and the user should try a lower number.
# Invalid input or numbers outside the range of 1 to 100 do not count as an attempt.
# If the user does not guess the number within 7 valid attempts, the game ends and reveals the correct number.

import random
attempts = 7
def display_rules():
    print("Welcome to the Number Guessing Game!\\n")
    print("I have selected a number between 1 and 100.")
    print("You have a maximum of 7 attempts to guess the number.\\n")

def play_game(number, attempt=1):
    if attempt > 7:
        print("\nGame Over!")
        print("The correct number was:", number)
        return

    guess = input(f"Attempt {attempt}/7 - Enter your guess(1-100): ")

    try:
        guess = int(guess)
    except ValueError:
        print("Please enter a valid nuber.\n")
        return play_game(number, attempt)

    if guess < 1 or guess > 100:
        print("Please enter a number between 1 and 100.\n")
        return play_game(number, attempt)

    check_guess = lambda x, y: "Correct! You guessed the number!" if x == y else(
        "low" if x < y else "high"
    )

    result = check_guess(guess, number)

    if result == "Correct! You guessed the number!":
        print("\nCongratulations! You guessed the number in", attempt, "attempts!")
    else:
        print(f"Your guess is too {result}. Try again.\n")
    play_game(number, attempt + 1)


# start the game
display_rules()
random_number = random.randint(1, 100)
play_game(random_number)
