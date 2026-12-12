import sys, random

player_choice = None
computer_choice = None
computer_random_number = None
wins = 0
losses = 0
ties = 0
playing = True

print("ROCK, PAPER, SCISSORS")

while playing:
    while True:

        print(f"{wins} Wins, {losses} Losses, {ties} Ties")
        print("Enter your move: (r)ock (p)aper (s)cissors or (q)uit")

        player_choice = input(">")

        if player_choice == "r" or player_choice == "R":
            player_choice = "ROCK"
            break
        elif player_choice == "p" or player_choice == "P":
            player_choice = "PAPER"
            break
        elif player_choice == "s" or player_choice == "S":
            player_choice = "SCISSORS"
            break
        elif player_choice == "q" or player_choice == "Q":
            playing = False
            break
        else:
            print("Not valid! Try again! \n")

    if not playing:
        print("Thanks for playing! Bye!")
        break

    print(f"{player_choice} versus...")

    computer_random_number = random.randint(1, 3)

    if computer_random_number == 1:
        computer_choice = "ROCK"
    elif computer_random_number == 2:
        computer_choice = "PAPER"
    else:
        computer_choice = "SCISSORS"
    print(computer_choice)

    if (
        (player_choice == "ROCK" and computer_choice == "SCISSORS")
        or (player_choice == "PAPER" and computer_choice == "ROCK")
        or (player_choice == "SCISSORS" and computer_choice == "PAPER")
    ):
        print("You win!")
        wins = wins + 1
    elif player_choice == computer_choice:
        print("It is a tie!")
        ties = ties + 1
    else:
        print("You lost!")
        losses = losses + 1

    print()


