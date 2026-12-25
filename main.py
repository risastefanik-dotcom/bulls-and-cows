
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


def validate_guess(guess: str) -> tuple[bool, str]:
    """Validate the user's guess and return an error message if invalid."""
    if len(guess) != 4:
        return False, "Your guess must contain exactly 4 digits."

    if not guess.isdigit():
        return False, "Your guess must contain only digits."

    if guess[0] == "0":
        return False, "Your guess cannot start with zero."

    if len(set(guess)) != 4:
        return False, "Each digit must be unique."

    return True, ""


def count_bulls_and_cows(
    secret_number: str, guess: str
) -> tuple[int, int]:
    """Count the number of bulls and cows in the user's guess."""
    bulls = 0
    cows = 0

    for i in range(4):
        if guess[i] == secret_number[i]:
            bulls += 1
        elif guess[i] in secret_number:
            cows += 1

    return bulls, cows


def play_game() -> int:
    """Run one round of the Bulls and Cows game."""
    secret_number = generate_secret_number()
    attempts = 0
    start_time = time.perf_counter()

    while True:
        guess = input("Enter a 4-digit number: ")

        is_valid, error_message = validate_guess(guess)

        if not is_valid:
            print(error_message)
            continue

        attempts += 1
        print(f"Attempt #{attempts}")

        bulls, cows = count_bulls_and_cows(secret_number, guess)

        bull_word = "bull" if bulls == 1 else "bulls"
        cow_word = "cow" if cows == 1 else "cows"

        print(f"{bulls} {bull_word}")
        print(f"{cows} {cow_word}")

        if bulls == 4:
            print("Congratulations! You guessed the number!")

            game_duration = time.perf_counter() - start_time

            print(f"Game duration: {game_duration:.2f} seconds")
            print(f"You guessed the number in {attempts} attempts!")

            return attempts


def main() -> None:
    """Run the game and allow the user to play multiple rounds."""
    print_intro()
    game_statistics = []

    while True:
        attempts = play_game()
        game_statistics.append(attempts)

        play_again = input("Do you want to play again? (yes/no): ").lower()

        if play_again != "yes":
            break

    print("\nGame statistics:")
    for i, attempts in enumerate(game_statistics, start=1):
        print(f"Game #{i}: {attempts} attempts")

    print("Thanks for playing!")


if __name__ == "__main__":
    main()
