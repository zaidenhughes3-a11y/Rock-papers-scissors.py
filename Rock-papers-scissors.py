# rock_paper_scissors.py
# AP Computer Science Principles Project
# Final Version: Multiple rounds, input validation, and scoreboard

import random

def get_user_choice():
    """Iteration 1 & 6: Get user's choice and validate input"""
    while True:
        choice = input("Enter your choice (rock, paper, scissors): ").lower()
        if choice in ["rock", "paper", "scissors"]:
            return choice
        print("Invalid input. Please enter 'rock', 'paper', or 'scissors'.")

def get_computer_choice():
    """Iteration 2: Generate computer's random choice"""
    return random.choice(["rock", "paper", "scissors"])

def determine_winner(user_choice, computer_choice):
    """Iteration 3: Determine winner of one round"""
    if user_choice == computer_choice:
        return "tie"
    elif (
        (user_choice == "rock" and computer_choice == "scissors") or
        (user_choice == "paper" and computer_choice == "rock") or
        (user_choice == "scissors" and computer_choice == "paper")
    ):
        return "user"
    else:
        return "computer"

def play_game():
    """Iteration 4-7: Main game loop with replay and scoreboard"""
    user_score = 0
    computer_score = 0

    print("=== Welcome to Rock, Paper, Scissors ===")
    
    while True:
        user_choice = get_user_choice()
        computer_choice = get_computer_choice()
        print(f"Computer chose: {computer_choice}")

        winner = determine_winner(user_choice, computer_choice)
        if winner == "tie":
            print("It's a tie!")
        elif winner == "user":
            print("You win this round!")
            user_score += 1
        else:
            print("Computer wins this round!")
            computer_score += 1

        # Show updated scoreboard
        print(f"Score -> You: {user_score} | Computer: {computer_score}\n")

        # Iteration 5: Ask user if they want to play again
        play_again = input("Do you want to play again? (yes/no): ").lower()
        if play_again != "yes":
            print("Thanks for playing! Final Score:")
            print(f"You: {user_score} | Computer: {computer_score}")
            break

if __name__ == "__main__":
    play_game()
