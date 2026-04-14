import random

choices = ["rock", "paper", "scissors"]

print("Welcome to Rock, Paper, Scissors!")
print("Enter your choice (rock, paper, scissors):")

while True:
    user_choice = input().lower()
    computer_choice = random.choice(choices)
    
    if user_choice not in choices:
        print("Invalid choice. Please enter rock, paper, or scissors.")
        continue
    
    print(f"Computer chose: {computer_choice}")
    
    if user_choice == computer_choice:
        print("It's a Draw!")
    
    elif (user_choice == "rock" and computer_choice == "scissors"):
        print("You Win! Rock beats Scissors.")
    elif (user_choice == "paper" and computer_choice == "rock"):
        print("You Win! Paper beats Rock.")
    elif (user_choice == "scissors" and computer_choice == "paper"):
        print("You Win! Scissors beats Paper.")
    else:
        print("You Lose! Better luck next time.")