# Number Detective

A command-line number-guessing game written in Python. The computer picks a secret number, and you use "too high" / "too low" clues to track it down before you run out of guesses.

## Overview

Number Detective lets the player choose a difficulty level, then guess a secret number chosen at random by the computer. After each guess, the game gives a clue (too high or too low) and shows how many guesses are left. The game checks all input, so typing letters or an out-of-range number won't crash it, and the player can play as many rounds as they like.

## Features

- Three difficulty levels with different ranges and guess limits
- "Too high" / "Too low" clues after every guess
- Limited number of guesses, with a counter showing guesses left
- Input validation for difficulty, guesses (whole numbers in range), and play-again answers
- Play-again option so you can start a new round without restarting the program

## Difficulty Levels

| Level  | Number Range | Guesses Allowed |
|--------|--------------|-----------------|
| Easy   | 1-10         | 5               |
| Medium | 1-50         | 7               |
| Hard   | 1-100        | 7               |


No extra libraries are needed. The program only uses Python's built-in `random` module.

## How to Play

1. Choose a difficulty by typing `easy`, `medium`, or `hard`.
2. Type a whole number within the given range as your guess.
3. Read the clue ("Too high!" or "Too low!") and guess again.
4. Find the secret number before you run out of guesses to win.
5. When the round ends, type `yes` or `no` to play again.

## Example

```
========================================
      WELCOME TO NUMBER DETECTIVE!
========================================
I'm thinking of a secret number.
Use my clues to track it down before you run out of guesses.

Choose a difficulty (easy / medium / hard): easy

I'm thinking of a number from 1 to 10. You get 5 guesses.

Your guess (1-10): 5
Too low!
Guesses left: 4

Your guess (1-10): 8
Too high!
Guesses left: 3

Your guess (1-10): 7

You cracked the case in 3 guess(es)! The number was 7.

Play again? (yes / no): no

Thanks for playing, detective. Case closed!
```

## Project Structure

```
number-detective/
├── main.py      # The full game
└── PROJECTREADME.md    # Project documentation
```

## Technologies Used

- Language: Python 3
- Libraries: `random` (built-in)


## Author

Kaylie Blood

Created November 30, 2026

## Videos
- [Code Demo](https://youtu.be/TIpN1ryxuf4)
- [Code Walkthrough](https://youtu.be/w9zgM4N-6gw)

Status: Ready for review
