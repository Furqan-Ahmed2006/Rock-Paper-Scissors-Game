import random
user_score = 0
computer_score = 0
def play_game():
    global user_score, computer_score 
    print("\n-----------Welcome to Rock, Paper and Scissors Game😊-----------")
    choices = ["rock", "paper", "scissors"]
    computer = random.choice(choices)
    while True:
        user = input("Please Select Your Choice (Rock, Paper, Scissors): ").lower()
        if user in choices:
            break
        else:
            print("❌ Invalid Choice! Please try again.")
    if user == computer:
        print("Game Tied!")
    elif (user == "scissors" and computer == "paper") or (user == "rock" and computer == "scissors") or (user == "paper" and computer == "rock"):
        print("🎉 Congratulations! You WIN!")
        user_score += 1
    else:
        print("😥 OH No, You Lose! Computer Wins👌")
        computer_score += 1
    print("Computer Choice:", computer)
    print(f"\n🏆 SCOREBOARD:")
    print(f"You: {user_score} | Computer: {computer_score}")
play_game()
while True:
    confirmation = input("\nDo you want to play again (yes/no): ").lower()
    if confirmation not in ["yes","no"]:
        print("❌ Please Select a Valid Confirmation: (yes/no)")
        continue
    if confirmation == "yes":
        play_game()
    else:
        print("\nGame Over! 🏁 Final Scores:")
        print(f"You: {user_score} | Computer: {computer_score}")
        break