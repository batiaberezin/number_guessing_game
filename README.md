# Number Guessing Game

A terminal-based Python game that challenges the player to guess a randomly generated number from 1 to 100.

## How the Game Works

- The computer selects one random number from 1 to 100.
- The player has 7 valid attempts.
- Invalid input and guesses outside the range do not count as attempts.
- After an incorrect guess, the game responds with `Too Low` or `Too High`.
- The player wins immediately by guessing the correct number.
- After 7 valid attempts, the game reveals the answer.

## Requirements

- Python 3
- No third-party packages are required

## Running the Game

From the project directory, run:

```bash
python3 guess_random_number.py
```

On systems where `python3` is unavailable, use:

```bash
python guess_random_number.py
```

## Project Structure

- `guess_random_number.py` — contains the `NumberGuessingGame` class and the application entry point

## Example

```text
Welcome to the Number Guessing Game!

Enter your guess: 50
Too Low

Enter your guess: 75
Too High
```