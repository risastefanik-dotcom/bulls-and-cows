import random
import time


def print_intro() -> None:
    """Display the welcome message and introduce the game."""
    print("Hi there!")
    print("-" * 47)
    print("I've generated a random 4 digit number for you.")
    print("Let's play a bulls and cows game.")
    print("-" * 47)


def generate_secret_number() -> str:
    """Generate a four-digit number with unique digits."""
    first_digit = random.choice("123456789")
    remaining_digits = "0123456789".replace(first_digit, "")
    other_digits = random.sample(remaining_digits, 3)

    return first_digit + "".join(other_digits)


def validate_guess(guess: str) -> bool:
    """Validate the user's guess."""
    if len(guess) != 4:
        return False

    if not guess.isdigit():
        return False

    if guess[0] == "0":
        return False

    if len(set(guess)) != 4:
        return False

    return True


print_intro()
secret_number = generate_secret_number()

while True:
    guess = input("Enter a 4-digit number: ")

    if not validate_guess(guess):
        print("Invalid input. Try again.")
        continue

    print("Valid input!")
    break