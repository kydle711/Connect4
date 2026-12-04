"""This is a fun CLI game for playing Connect 4. It supports different color pieces,
allows two players to go against each other on a shared machine, and will automatically
detect the winner. I recommend running this directly from your command line."""

from gameboard import GameBoard
from gamepiece import GamePiece
from title import Title

# winner flag
four_in_a_row = False

# Initialize gameboard and print opening title
connect4 = GameBoard()
title = Title()
title.display_opening_title()

# Reference for validating player's color input
available_colors = ["red", "green", "yellow", "white"]
player1_color = ""
player2_color = ""

print("PLAYER 1: Choose your color.")
while player1_color not in available_colors:
    player1_color = input("Please enter red, green, yellow, or white: ")

print("\n\nPLAYER 2: Choose your color.")
while player2_color not in available_colors or player2_color == player1_color:
    player2_color = input("Please select a different color: ")

# Initialize player objects with chosen player color and player ID
player1 = GamePiece(player1_color)

player2 = GamePiece(player2_color)

connect4.initialize_players(player1, player2)

# Render empty gameboard
connect4.display()

# Main loop
while True:
    connect4.next_turn()
    four_in_a_row = connect4.check_victory()
    if four_in_a_row:
        break
    connect4.switch_players()


# When loop breaks, print the winner
print(f"VICTORY!! {connect4.active_player} has won the game!")
