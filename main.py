#Kent Tran, Matthew Trinh
#September 30, 2025
#Yahtzee: A dice game where players roll three dice and score based on the outcome.

import check_input
from player import Player

def take_turn(player):
    player.roll_dice()

    print(player)

    if player.has_three_of_a_kind():
        print("You got 3 of a kind!")
    elif player.has_series():
        print("You got a series of 3!")
    elif player.has_pair():
        print("You got a pair!")
    else:
        print("Aww. Too Bad.")

    print("Score = " + str(player.points))

def main():
    print("-Yahtzee-")

    player = Player()

    while True:
        take_turn(player)

        if not check_input.get_yes_no("Play again? (Y/N): "):
            break

    print("Game Over.")
    print("Final Score = " + str(player.points))

main()