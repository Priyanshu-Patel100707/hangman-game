# Hangman Game

A simple console-based Hangman game written in Python.

## Features
- 5 predefined words chosen randomly
- 6 incorrect guesses allowed
- Input validation

## How to Run
python hangman.py

## Concepts Used
random, while loop, if-else, strings, lists




import random

# List of 5 predefined words
words = ["python", "program", "hangman", "computer", "keyboard"]

# Pick a random word
secret_word = random.choice(words)

guessed_letters = []      # all letters the player has tried
wrong_guesses = 0
max_wrong = 6

print("Welcome to Hangman!")
print("Guess the word one letter at a time. You have 6 incorrect guesses.\n")

while wrong_guesses < max_wrong:
    # Build the display string, e.g. "p _ t _ o _"
    display = ""
    for letter in secret_word:
        if letter in guessed_letters:
            display += letter + " "
        else:
            display += "_ "

    print("Word:", display)
    print("Wrong guesses left:", max_wrong - wrong_guesses)
    print("Guessed so far:", ", ".join(guessed_letters))

    # Check for win
    if "_" not in display:
        print("\nCongratulations! You guessed the word:", secret_word)
        break

    guess = input("\nEnter a letter: ").lower()

    # Validate input
    if len(guess) != 1 or not guess.isalpha():
        print("Please enter a single letter.\n")
        continue

    if guess in guessed_letters:
        print("You already guessed that letter.\n")
        continue

    guessed_letters.append(guess)

    if guess in secret_word:
        print("Good guess!\n")
    else:
        wrong_guesses += 1
        print("Wrong guess!\n")

# If the loop ended because the player ran out of guesses
if wrong_guesses == max_wrong:
    print("Game over! The word was:", secret_word)
