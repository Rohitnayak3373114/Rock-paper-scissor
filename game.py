import random

player_score = 0
computer_score = 0
draws = 0


playing = True

while playing:
    print("================================")
    print("    ROCK PAPER SCISSORS    ")
    print("================================")

    player = input("Enter rock, paper or scissors: ").lower()

    if player not in ["rock", "paper", "scissors"]:
        print("Invalid choice! Please restart the game.")
        exit()

    print("Your choice is:", player)

    computer = random.choice(["rock","paper","scissors"])

    
    print("Computer selected:",computer)

    if player == computer:
        print("It's a Draw!")
        draws +=1

    elif player == "rock" and computer == "scissors":
        print("You Win!")
        player_score += 1


    elif player == "paper" and computer == "rock":
        print("You Win!")
        player_score +=1

    elif player == "scissors" and computer == "paper":
        print("You Win!")
        player_score += 1

    else:
        print("computer Wins!")
        computer_score += 1

    print("\n===== SCOREBOARD =====")
    print("Your score:", player_score)
    print("Computer score:", computer_score)
    print("Draws:", draws)

    if player_score == 3:

        print("\n YOU ARE THE CAMPION!")
        playing = False
    
    elif computer_score == 3:
        print("\n COMPUTER IS THE CHAMPION!")
        playing = False

    play_again = input("Play again? (yes/no):").lower()

    if play_again != "yes":
        playing = False
        print("Thanks for Playing!")


