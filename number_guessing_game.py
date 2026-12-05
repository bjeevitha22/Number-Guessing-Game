import random

print("================================")
print("NUMBER GUESSING GAME")
print("================================")

secret_number = random.randint(1, 100)
attempts = 0

print("I have selected a number between 1 and 100.")
print("Try to guess the number!")

while True:

    guess = int(input("\nEnter your guess: "))
    attempts = attempts + 1

    if guess > secret_number:
        print("Too high!!Try again.")
    elif guess < secret_number:
        print("Too low!!Try again.")
    else:
        print("\nCongratulations! You guessed the correct number.")
        print("The secret number is:", secret_number)
        print("Total attempts:", attempts)
        break

print("\nThank you for playing!")