"""

Course 1, Practice Project: Rock-paper-scissors-lizard-Spock

Write a function rpsls(player_choice) that plays one round of
rock-paper-scissors-lizard-Spock against the computer. The computer picks
at random, and the function prints both choices and the winner.

Each choice is given a number from 0 to 4:

    0 - rock, 1 - Spock, 2 - paper, 3 - lizard, 4 - scissors

In this order, each choice beats the two before it and loses to the two
after it, wrapping around at the ends.

"""

import random


def name_to_number(name):
    """
    Input:
      name - "rock", "Spock", "paper", "lizard" or "scissors"

    Returns:
      The matching number from 0 to 4, or None if the name is not valid.
    """
    if name == "rock":
        return 0
    elif name == "Spock":
        return 1
    elif name == "paper":
        return 2
    elif name == "lizard":
        return 3
    elif name == "scissors":
        return 4
    else:
        print("Error:", name, "is not a valid choice")
        return None


def number_to_name(number):
    """
    Input:
      number - an integer from 0 to 4

    Returns:
      The matching name, or None if the number is out of range.
    """
    if number == 0:
        return "rock"
    elif number == 1:
        return "Spock"
    elif number == 2:
        return "paper"
    elif number == 3:
        return "lizard"
    elif number == 4:
        return "scissors"
    else:
        print("Error:", number, "is not between 0 and 4")
        return None


def rpsls(player_choice):
    """
    Play one round against the computer and print the result.

    Input:
      player_choice - "rock", "Spock", "paper", "lizard" or "scissors"
    """
    print()
    player_number = name_to_number(player_choice)
    if player_number is None:
        return
    print("Player chooses", player_choice)

    comp_number = random.randrange(5)
    comp_choice = number_to_name(comp_number)
    print("Computer chooses", comp_choice)

    difference = (comp_number - player_number) % 5
    if difference == 0:
        print("Player and computer tie!")
    elif difference <= 2:
        print("Computer wins!")
    else:
        print("Player wins!")


if __name__ == "__main__":
    rpsls("rock")
    rpsls("Spock")
    rpsls("paper")
    rpsls("lizard")
    rpsls("scissors")