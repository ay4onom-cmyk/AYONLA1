# Number guessing game

# Generate a random number between 1 and 100
import random


secret_number = random.randint(1, 100)

# Set the maximum number of attempts
max_attempts = 7
attempts = 0

print("🎯 Welcome to the Number Guessing Game!")
print("I have selected a number between 1 and 100.")
print(f"You have {max_attempts} attempts to guess it.\n")

# Game loop
while attempts < max_attempts:
    try:
        guess = int(input("Enter your guess: "))
        attempts += 1

        if guess < secret_number:
            print("Too low! Try again.\n")
        elif guess > secret_number:
            print("Too high! Try again.\n")
        else:
            print(f"🎉 Congratulations! You guessed the number in {attempts} attempts.")
            break

    except ValueError:
        print("⚠️ Please enter a valid number.\n")

# If the player runs out of attempts
if attempts == max_attempts and guess != secret_number:
    print(f"❌ Game over! The correct number was {secret_number}.")
