import random

player = None
opponent = None
score_player = 0
score_opponent = 0

while score_player < 3 and score_opponent < 3:
    player = input("Choose between rock, paper and scissors.").lower()

    if player not in ["rock", "paper", "scissors"]:
        print("Invalid choice! Please choose rock, paper or scissors.")
        continue
    
    opponent = random.choice(["rock", "paper", "scissors"])
    print(f"Opponent chose {opponent}!")

    if player == "rock" and opponent == "scissors":
        score_player += 1
        print("You win this round!")

    elif player == "paper" and opponent == "rock":
        score_player += 1
        print("You win this round!")

    elif player == "scissors" and opponent == "paper":
        score_player += 1
        print("You win this round!")

    elif player == opponent:
        print("Draw!")

    else:
        score_opponent += 1
        print("Opponent wins this round!")

if score_player > score_opponent:
    print(f"You win! Final score: {score_player} - {score_opponent}")

else:
    print(f"Opponent wins! Final score: {score_player} - {score_opponent}")