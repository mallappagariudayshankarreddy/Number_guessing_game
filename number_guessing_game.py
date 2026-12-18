"""Number Guessing Game

The computer picks a secret number. You guess until you find it
or run out of attempts. Your best score is saved in a file.
"""

import random
from pathlib import Path

# The high score is stored next to this script
SCORE_FILE = Path(__file__).with_name("highscores.txt")

# difficulty name -> (highest number, max attempts)
LEVELS = {
    "1": ("Easy", 50, 10),
    "2": ("Medium", 100, 7),
    "3": ("Hard", 500, 5),
}


def load_best(level_name):
    """Return the best (lowest) attempts saved for a level, or None."""
    if not SCORE_FILE.exists():
        return None
    for line in SCORE_FILE.read_text().splitlines():
        name, _, value = line.partition(":")
        if name == level_name and value.isdigit():
            return int(value)
    return None


def save_best(level_name, attempts):
    """Save a new best score for a level."""
    scores = {}
    if SCORE_FILE.exists():
        for line in SCORE_FILE.read_text().splitlines():
            name, _, value = line.partition(":")
            if value.isdigit():
                scores[name] = int(value)
    scores[level_name] = attempts
    text = "\n".join(f"{name}:{value}" for name, value in scores.items())
    SCORE_FILE.write_text(text + "\n")


def choose_level():
    """Ask the player to pick a difficulty."""
    print("\nChoose a difficulty:")
    for key, (name, top, tries) in LEVELS.items():
        print(f"  {key}. {name} (1-{top}, {tries} attempts)")
    while True:
        choice = input("Your choice (1/2/3): ").strip()
        if choice in LEVELS:
            return LEVELS[choice]
        print("Please type 1, 2 or 3.")


def get_guess(top):
    """Keep asking until the player enters a valid whole number in range."""
    while True:
        text = input("Your guess: ").strip()
        try:
            guess = int(text)
        except ValueError:
            print("That's not a number. Try again.")
            continue
        if not 1 <= guess <= top:
            print(f"Enter a number between 1 and {top}.")
            continue
        return guess


def give_hint(guess, secret, top):
    """Tell the player how close they are."""
    gap = abs(guess - secret)
    if gap <= max(2, top // 50):
        return "Very hot!"
    if gap <= top // 10:
        return "Warm."
    return "Cold."


def play_round():
    """Play one full game. Returns nothing."""
    level_name, top, max_attempts = choose_level()
    secret = random.randint(1, top)
    attempts = 0
    best = load_best(level_name)

    print(f"\nI'm thinking of a number from 1 to {top}.")
    print(f"You have {max_attempts} attempts.", end=" ")
    if best is not None:
        print(f"Best score on {level_name}: {best} attempts.")
    else:
        print()

    while attempts < max_attempts:
        print(f"\nAttempts left: {max_attempts - attempts}")
        guess = get_guess(top)
        attempts += 1

        if guess == secret:
            print(f"\nCorrect! You got it in {attempts} attempts.")
            if best is None or attempts < best:
                save_best(level_name, attempts)
                print("New high score!")
            return

        direction = "Too low!" if guess < secret else "Too high!"
        print(direction, give_hint(guess, secret, top))

    print(f"\nGame over! The number was {secret}.")


def main():
    print("=== Number Guessing Game ===")
    while True:
        play_round()
        again = input("\nPlay again? (y/n): ").strip().lower()
        if again != "y":
            print("Thanks for playing!")
            break


if __name__ == "__main__":
    main()
