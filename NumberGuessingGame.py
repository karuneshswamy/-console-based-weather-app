'''
Core Logic:
The computer generates a secret random number between 1 and 100.
The user is prompted to guess the number.
The program tells the user if their guess is too high or too low.
The loop continues until the user guesses the correct number.'''

import random

secret_number = random.randint(1, 100) # Corrected to 1-100 to match the prompt
print("Welcome to the number guessing game!")

guess = 0

while guess != secret_number:
    try:
        guess = int(input("Guess a number between 1 and 100: "))

        if guess < 1 or guess > 100:
            print("Please enter a number between 1 and 100.")
        # --- This is the new logic block ---
        elif guess < secret_number:
            print("Too low! Try again.")
        elif guess > secret_number:
            print("Too high! Try again.")
        else:
            print(f"Congratulations! You guessed the secret number: {secret_number}")
        # ------------------------------------

    except ValueError:
        print("Invalid input. Please enter a number.")

