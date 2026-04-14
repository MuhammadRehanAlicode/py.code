import random

choice = ["rock", "paper", "scissors"]

print ("rock", "paper", "scissors")
print("Welcome to my game! Let's start and guess any option given above")

while True:
    user_choice = input("Enter your choice: ").lower()
    computer_choice = random.choice(choice)
    print("Computer chose:", computer_choice)

    if user_choice not in choice:
        print("Invalid choice! Please enter rock, paper, or scissors.")
        continue
    if user_choice == computer_choice:
        print("It's a draw!")
    elif (user_choice == "rock" and computer_choice == "scissors") or \
         (user_choice == "paper" and computer_choice == "rock") or \
         (user_choice == "scissors" and computer_choice == "paper"):
        print("You win! Congratulations.")
    else:
        print("You lose! Better luck next time.")