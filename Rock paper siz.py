import random

def get_choices():
    player_choice = input ("Enter a choice (rock, paper, scissors:) ")
    options = ["rock", "paper", "scissors"]
    computer_choice = random.choice(options)
    choices = {"player" : player_choice, "computer": computer_choice}
    return choices

def check_win(Player, computer):
    print(f"you chose {Player}, computer chose {computer}")
    if Player == computer:
        return "It's a tie!"
    elif Player == "rock":
     if computer == "scissors":
        return  "Rock smashes scissors! You win!"
     else:
        return "paper covers rock! You lose."
    elif Player == "paper":
     if computer == "rock":
        return  "paper covers rock! You win!"
     else:
        return "Scissors cuts paper! You lose."
    elif Player == "scissors":
     if computer == "paper":
        return  "Scissors cuts paper! You win!"
     else:
        return "Rock smashes scissors! You lose."

choices = get_choices()
result = check_win(choices["player"], choices["computer"])
print(result)