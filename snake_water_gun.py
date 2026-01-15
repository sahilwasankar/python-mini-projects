import random

# Snake Water Gun Game
# Rules:
# Snake beats Water
# Water beats Gun
# Gun beats Snake

def get_computer_choice():
    return random.choice(["s", "w", "g"])

def get_user_choice():
    while True:
        choice = input("Enter your choice (s/w/g): ").lower()
        if choice in ["s", "w", "g"]:
            return choice
        else:
            print("Invalid input. Please enter s, w, or g.")

def decide_winner(user, computer):
    if user == computer:
        return "draw"
    elif (user == "s" and computer == "w") or \
         (user == "w" and computer == "g") or \
         (user == "g" and computer == "s"):
        return "win"
    else:
        return "lose"

def play_game():
    user_score = 0
    computer_score = 0

    while True:
        user = get_user_choice()
        computer = get_computer_choice()

        print(f"Computer chose: {computer}")

        result = decide_winner(user, computer)

        if result == "win":
            print("You win!")
            user_score += 1
        elif result == "lose":
            print("Computer wins!")
            computer_score += 1
        else:
            print("It's a draw!")

        print(f"Score → You: {user_score} | Computer: {computer_score}")

        play_again = input("Play again? (y/n): ").lower()
        if play_again != "y":
            break

    print("Thanks for playing!")

play_game()
