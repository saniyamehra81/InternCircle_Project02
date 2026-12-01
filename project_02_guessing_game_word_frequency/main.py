import random
import re
from collections import Counter
from pathlib import Path


def play_guessing_game():
    """Play a number guessing game with an attempt-based score."""
    secret_number = random.randint(1, 100)
    max_attempts = 10
    score_per_game = 100

    print("\n===== NUMBER GUESSING GAME =====")
    print("I have selected a number between 1 and 100.")
    print(f"You have {max_attempts} attempts to guess it.")

    for attempt in range(1, max_attempts + 1):
        while True:
            raw_guess = input(f"Attempt {attempt}/{max_attempts} - Enter your guess: ").strip()
            try:
                guess = int(raw_guess)
                if 1 <= guess <= 100:
                    break
                print("Please enter a number between 1 and 100.")
            except ValueError:
                print("Invalid input. Please enter a whole number.")

        if guess == secret_number:
            score = max(0, score_per_game - (attempt - 1) * 10)
            print(f"Correct! You guessed the number in {attempt} attempt(s).")
            print(f"Your score: {score}/100")
            return

        if guess < secret_number:
            print("Too low! Try a higher number.")
        else:
            print("Too high! Try a lower number.")

    print(f"\nGame over! The correct number was {secret_number}.")
    print("Your score: 0/100")


def analyze_word_frequency():
    """Read a text file and display the most common words."""
    print("\n===== WORD FREQUENCY ANALYZER =====")
    file_name = input(
        "Enter text file path (press Enter for sample_text.txt): "
    ).strip()

    if not file_name:
        file_name = "sample_text.txt"

    file_path = Path(file_name)

    try:
        with file_path.open("r", encoding="utf-8") as file:
            text = file.read()
    except FileNotFoundError:
        print(f"Error: File not found: {file_path}")
        return
    except PermissionError:
        print(f"Error: Permission denied: {file_path}")
        return
    except UnicodeDecodeError:
        print("Error: Could not read the file as UTF-8 text.")
        return
    except OSError as error:
        print(f"Error while reading file: {error}")
        return

    # Keep alphabetic words and make counting case-insensitive.
    words = re.findall(r"[A-Za-z]+", text.lower())

    if not words:
        print("The file is empty or contains no readable words.")
        return

    word_counts = Counter(words)
    print(f"\nTotal words: {len(words)}")
    print(f"Unique words: {len(word_counts)}")
    print("\nMost common 10 words:")

    for word, count in word_counts.most_common(10):
        print(f"{word:<15} {count}")


def main():
    """Show the application menu until the user exits."""
    while True:
        print("\n========== PROJECT 02 ==========")
        print("1. Play Number Guessing Game")
        print("2. Analyze Word Frequency")
        print("3. Exit")

        choice = input("Choose an option (1-3): ").strip()

        if choice == "1":
            play_guessing_game()
        elif choice == "2":
            analyze_word_frequency()
        elif choice == "3":
            print("Thanks for using Project 02!")
            break
        else:
            print("Invalid choice. Please enter 1, 2, or 3.")


if __name__ == "__main__":
    main()
