# Project 02: Number Guessing Game & Word Frequency Analyzer

## Project Overview
This project is a menu-driven Python command-line application with two tools:

1. **Number Guessing Game** — the computer chooses a random number from 1 to 100. The player has up to 10 attempts to guess it.
2. **Word Frequency Analyzer** — reads a text file and displays the 10 most common words.

## Features

### Number Guessing Game
- Uses Python's `random` module to select one secret number per game.
- Accepts guesses from 1 to 100.
- Validates non-numeric and out-of-range input.
- Shows whether each guess is too high or too low.
- Counts attempts and calculates a score.

### Word Frequency Analyzer
- Reads a UTF-8 text file safely using a `with` block.
- Counts words without case sensitivity.
- Ignores punctuation.
- Displays total words, unique words, and the 10 most common words.
- Handles missing, unreadable, and empty files.

## Scoring Rule
The player starts with **100 points**. Each incorrect attempt reduces the possible score by **10 points**.
- Correct on attempt 1: 100 points
- Correct on attempt 2: 90 points
- Correct on attempt 3: 80 points
- ...
- Correct on attempt 10: 10 points
- No correct guess in 10 attempts: 0 points

## Files
- `main.py` — complete application
- `sample_text.txt` — sample file for testing word frequency
- `submission_notes.txt` — short assignment submission note and sample-run examples

## How to Run
1. Extract this ZIP file.
2. Open the extracted folder in VS Code.
3. Open the VS Code terminal.
4. Run:

   ```bash
   python main.py
   ```

5. Choose option 1 to play the game or option 2 to analyze a text file.

For the word analyzer, press Enter at the file-path prompt to use `sample_text.txt`, or enter another text file path.

## Important Note About Common Words
Words such as **the**, **and**, and **is** may appear near the top because they occur frequently. This project reports raw word frequency and does not remove stop words.

## Concepts Used
- `random` module
- Dictionaries and `collections.Counter`
- File handling with `with`
- Regular expressions for extracting words
- Sorting by frequency using `most_common()`
- Functions, loops, conditionals, and exception handling

## Requirements
- Python 3.8 or newer
- No external packages required

## Author
Abhi
