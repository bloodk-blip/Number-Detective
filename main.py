'''
Program Name - Number Detective
Overview - A number guessing game. Computer picks a "secret" number and the user tries to guess the number using "too high"
           and "too low" clues given by the computer.

Author - Kaylie Blood
CS Final Project 2026
'''

import random

# Difficulty settings: name -> (highest possible number, number of guesses allowed)
DIFFICULTIES = {
    "easy": (10, 5),
    "medium": (50, 7),
    "hard": (100, 7),
}


def show_instructions():
    """Print a welcome message and explain how to play."""
    print("=" * 40)
    print("      WELCOME TO NUMBER DETECTIVE!")
    print("=" * 40)
    print("I'm thinking of a secret number.")
    print("Use my clues to track it down before you run out of guesses.\n")


def choose_difficulty():
    """Ask the player to pick a difficulty until they enter a valid one.

    Returns:
        tuple: (highest possible number, number of guesses allowed)
    """
    while True:
        choice = input("Choose a difficulty (easy / medium / hard): ").strip().lower()
        if choice in DIFFICULTIES:
            return DIFFICULTIES[choice]
        print("Hmm, I didn't recognize that. Please type easy, medium, or hard.")


def get_guess(low, high):
    """Prompt for a guess and keep asking until it is a whole number in range.

    Args:
        low (int): the lowest allowed guess.
        high (int): the highest allowed guess.

    Returns:
        int: the player's valid guess.
    """
    while True:
        text = input(f"Your guess ({low}-{high}): ").strip()
        try:
            guess = int(text)
        except ValueError:
            print("That's not a whole number. Try again!")
            continue
        if low <= guess <= high:
            return guess
        print(f"Out of range! Pick a number from {low} to {high}.")


def play_round():
    """Play one full round of the game and print the result."""
    high, max_guesses = choose_difficulty()
    secret = random.randint(1, high)
    print(f"\nI'm thinking of a number from 1 to {high}. You get {max_guesses} guesses.\n")

    for guesses_used in range(1, max_guesses + 1):
        guess = get_guess(1, high)
        if guess == secret:
            print(f"\nYou cracked the case in {guesses_used} guess(es)! The number was {secret}.")
            return
        elif guess < secret:
            print("Too low!")
        else:
            print("Too high!")
        print(f"Guesses left: {max_guesses - guesses_used}\n")

    print(f"Out of guesses! The secret number was {secret}.")


def ask_play_again():
    """Ask whether the player wants another round.

    Returns:
        bool: True if the player wants to play again, False otherwise.
    """
    while True:
        answer = input("\nPlay again? (yes / no): ").strip().lower()
        if answer in ("yes", "y"):
            return True
        if answer in ("no", "n"):
            return False
        print("Please answer yes or no.")


def main():
    """Run the game: show instructions, then play rounds until the player quits."""
    show_instructions()
    playing = True
    while playing:
        play_round()
        playing = ask_play_again()
    print("\nThanks for playing, detective. Case closed!")


if __name__ == "__main__":
    main()