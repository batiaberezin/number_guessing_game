import random

def generateRandomNumber(x: int, y: int) -> int:
    return random.randint(x, y)

def getMaximumAttempts(attempts: int) -> str:
    return attempts

def isGuessCorrect(randomNumber: int, guess: int) -> bool:
    return randomNumber == guess

def isNumberTooLow(randomNumber: int, guess: int) -> bool:
    return randomNumber > guess

def isGuessTooHigh(randomNumber: int, guess: int) -> bool:
    return randomNumber < guess

def isGuessValid(x: int, y: int, guess: int) -> bool:
    return guess in range(x, y)

def isMoreAtemmptsLeft(currentAttempt: int, maxAttempts: int) -> bool:
    return currentAttempt > maxAttempts

def playGame(): 
    pass

'''
Number Guessing Game is a game in which the computer randomly selects a number between 1 and 100. The user must guess the number within a limited number of attempts. After each incorrect guess, the program provides a hint indicating whether the guess is too low or too high.

In this game, randint() is used to generate a random number within the specified range.
Winning Rules
1. Computer generates a random number between 1 and 100.
2. User has a maximum of 7 attempts to guess the number.
3. User wins immediately if the guess matches the randomly generated number.
4. If the guess is lower than the selected number, the program displays "Too Low" and the user should try a higher number.
5. If the guess is higher than the selected number, the program displays "Too High" and the user should try a lower number.
6. Invalid input or numbers outside the range of 1 to 100 do not count as an attempt.
7. If the user does not guess the number within 7 valid attempts, the game ends and reveals the correct number.
'''
def displayRules():
    pass


def main():
    pass