
import random

# List of 5 predefined words
words = ["apple", "mango", "python", "tiger", "chair"]

# Computer randomly selects a word
secret_word = random.choice(words)

# Store guessed letters
guessed_letters = []

# Maximum incorrect attempts
attempts = 6

print("Welcome to Hangman Game!")
print("Guess the word one letter at a time.")

# Game loop
while attempts > 0:

    # Display guessed word
    display_word = ""

    for letter in secret_word:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "

    print("\nWord:", display_word)
    print("Remaining attempts:", attempts)

    # Check whether player guessed the word
    if all(letter in guessed_letters for letter in secret_word):
        print("Congratulations! You won!")
        break

    # Get input from player
    guess = input("Enter a letter: ").lower()

    # Validate input
    if len(guess) != 1 or not guess.isalpha():
        print("Please enter only one alphabet!")
        continue

    if guess in guessed_letters:
        print("You already guessed this letter!")
        continue

    guessed_letters.append(guess)

    # Check the guessed letter
    if guess in secret_word:
        print("Correct guess!")
    else:
        attempts -= 1
        print("Wrong guess!")

else:
    print("\nGame Over!")
    print("The correct word was:", secret_word)