import random

class NumberGuessingGame:
    def __init__(
        self,
        min_number: int,
        max_number: int,
        max_attempts: int,
    ) -> None:
        self.min_number = min_number
        self.max_number = max_number
        self.max_attempts = max_attempts
        self.random_number = self.generate_random_number()
        self.current_attempt = 0

    def generate_random_number(self) -> int:
        return random.randint(self.min_number, self.max_number)

    def get_maximum_attempts(self) -> int:
        return self.max_attempts

    def is_guess_correct(self, guess: int) -> bool:
        return self.random_number == guess

    def is_number_too_low(self, guess: int) -> bool:
        return self.random_number > guess

    def is_guess_too_high(self, guess: int) -> bool:
        return self.random_number < guess

    def is_guess_valid(self, guess: int) -> bool:
        return self.min_number <= guess <= self.max_number

    def is_more_attempts_left(self) -> bool:
        return self.current_attempt < self.get_maximum_attempts()

    def display_rules(self) -> str:
        """Return the welcome message and game rules."""
        return """Welcome to the Number Guessing Game!

The computer randomly selects a number between 1 and 100. You must guess the number within 7 attempts. After each incorrect guess, the game will tell you whether your guess is too low or too high.

Winning Rules:
1. The computer generates a random number between 1 and 100.
2. You have a maximum of 7 attempts to guess the number.
3. You win immediately if your guess matches the randomly generated number.
4. If your guess is lower than the selected number, the game displays "Too Low" and you should try a higher number.
5. If your guess is higher than the selected number, the game displays "Too High" and you should try a lower number.
6. Invalid input or numbers outside the range of 1 to 100 do not count as an attempt.
7. If you do not guess the number within 7 valid attempts, the game ends and reveals the correct number."""

    def play_game(self) -> None:
        print(self.display_rules())

        while self.is_more_attempts_left():
            try:
                guess = int(input("\nEnter your guess: ").strip())
            except ValueError:
                print("Invalid input. Please enter a whole number.")
                continue

            if not self.is_guess_valid(guess):
                print("Invalid guess. Please enter a number between 1 and 100.")
                continue

            self.current_attempt += 1

            if self.is_guess_correct(guess):
                print(
                    f"Congratulations! You guessed the number in "
                    f"{self.current_attempt} attempt(s)."
                )
                return

            if self.is_number_too_low(guess):
                print("Too Low")
            elif self.is_guess_too_high(guess):
                print("Too High")

        print(f"\nNo attempts left. The correct number was {self.random_number}.")


def main() -> None:
    min_number = 1
    max_number = 100
    max_attempts = 7

    game = NumberGuessingGame(min_number, max_number, max_attempts)
    game.play_game()


if __name__ == "__main__":
    main()