from itertools import count
import random

generated_number = random.randint(1, 10)
count = 0
print("Welcome to the Number Guessing Game!")
print("I have generated a number between 1 and 10. Can you guess it?")

while True:
    user_guess = int(input("Enter your guess: "))
    count += 1
    
    if count > 2:
        print("You've used all your attempts. The number was:", generated_number)
        break

    if user_guess < generated_number:
        print("Too low! Try again.")
    elif user_guess > generated_number:
        print("Too high! Try again.")
    else:
        print("Congratulations! You've guessed the number!")
        break