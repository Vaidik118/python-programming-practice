# 19_mini_projects/03_number_guessing_game.py

import random


def play_game():
    secret_number = random.randint(1, 100)
    attempts = 0
    max_attempts = 7

    print("=" * 40)
    print("       NUMBER GUESSING GAME")
    print("=" * 40)
    print("Guess a number between 1 and 100.")
    print(f"You have {max_attempts} attempts.")
    print()

    while attempts < max_attempts:
        try:
            guess = int(
                input(f"Attempt {attempts + 1}/{max_attempts}: Enter your guess: ")
            )
        except ValueError:
            print("Invalid input! Enter an integer.")
            continue

        if not 1 <= guess <= 100:
            print("Choose a number between 1 and 100.")
            continue

        attempts += 1

        if guess == secret_number:
            print(f"\n🎉 Correct! The number was {secret_number}.")
            print(f"You guessed it in {attempts} attempt(s).")
            break

        elif guess < secret_number:
            print("Too low! Try a higher number.")

        else:
            print("Too high! Try a lower number.")

        print(f"Attempts remaining: {max_attempts - attempts}\n")

    else:
        print(f"\nGame over! The correct number was {secret_number}.")

    print("=" * 40)


if __name__ == "__main__":
    while True:
        play_game()

        again = input("Play again? (yes/no): ").strip().lower()

        if again not in ("yes", "y"):
            print("Thanks for playing!")
            break

        print()