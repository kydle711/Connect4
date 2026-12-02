from typing import List, Tuple

from gamepiece import GamePiece


class GameBoard:
    """Gameboard class is responsible for displaying an empty board as well as saving position
    of players tokens as the game progresses
    """

    # This represents a blank half tile. A full tile can be rendered from this string.
    # The encoding sets print color of the font to blue
    blank_space = (
        "\033[34m#########\033[0m\n\033[34m##     ##\033[0m\n\033[34m#       #\033[0m"
    )

    def __init__(self):
        """This initializes the game board grid with a 3D list. Each row is represented by the second
        dimension. the columns are represented by the third dimension. After initializing the grid, it is
        populated with blank tiles.

        grid and score_grid are structured like this:

                        [
                            [[], [], [], [], [], [], []],
                            [[], [], [], [], [], [], []],
                            [[], [], [], [], [], [], []],
                            [[], [], [], [], [], [], []],
                            [[], [], [], [], [], [], []],
                            [[], [], [], [], [], [], []],
                        ]
        """

        self.grid: list[list[list[str | None]]] = [
            [[self.blank_space] for i in range(7)] for i in range(6)
        ]

        # Score grid initializes to zero and each spot will be filled with player's number for keeping track of spaces
        self.score_grid: list[list[list[int]]] = [
            [[0] for i in range(7)] for i in range(6)
        ]

    def _display_column_markers(self):
        print(
            "===============================================================\n"
            "H        H        H        H        H        H        H       H\n"
            "H    1   H    2   H    3   H    4   H    5   H    6   H   7   H\n"
            "H        H        H        H        H        H        H       H\n"
            "==============================================================="
        )

    def display(self):
        """This converts the grid into a format that can be printed to the console.
        Print sequence allows the 3 line string at Gameboard.blank_space to be
        printed as a 5 line tile."""
        print_sequence = (0, 1, 2, 1, 0)
        print("\n\n\n\n\n\n\n\n\n")  # white space between each board

        self._display_column_markers()

        # Reformat the grid to allow multi-line strings to print horizontally across the console
        for row in self.grid:
            rendered_row = [[], [], []]
            # blank_row = rendered_row
            for board_space in row:
                rendered_line = board_space.split("\n")
                for line in rendered_line:
                    rendered_row[rendered_line.index(line)].append(line)

            for index in print_sequence:
                print("".join(rendered_row[index]))

    def next_turn(self, active_player):
        """Takes player input and places token"""

        while True:
            player_input = input(f"\n{active_player}, please select a column: ")
            success = self.place_token(active_player, int(player_input))
            if success:
                break

        self.display()

    def switch_players(self, active_player, next_player):
        """Switches each player between active player and next player every turn"""
        placeholder = active_player
        active_player = next_player
        next_player = placeholder
        return active_player, next_player

    def place_token(self, active_player: GamePiece, column: int) -> bool:
        """Replace the lowest available spot in a selected column with a player's token."""
        for i in range(6, 0, -1):
            if self.grid[i - 1][column - 1] == GameBoard.blank_space:
                self.grid[i - 1][column - 1] = active_player.player_token
                self.score_grid[i - 1][column - 1] = active_player.id
                return True

        print("That row is full! Try another one")

        return False

    def check_victory(self, player_id: int) -> bool:
        """Checks for sequences of 4 after every turn. This function accomplishes this by using several nested
        functions to iterate across the board several different ways.
        """

        def _advance_home(home: List[int]) -> List[int]:
            if home[1] < 6:
                home[1] += 1
            else:
                home[0] += 1  # increment up a row and restart at the first index
                home[1] = 0
            return home

        def _is_in_bounds(coordinates: list) -> bool:
            return -1 < coordinates[0] < 6 and -1 < coordinates[1] < 7

        def _increment(start: list[int], direction: list[int]) -> list[int]:
            return [start[0] + direction[0], start[1] + direction[1]]

        def _get_direction(start: list[int], match: list[int]) -> list[int]:
            return [match[0] - start[0], match[1] - start[1]]

        def _check_match(active_player_id: int, coordinate: list[int]) -> bool:
            return self.score_grid[coordinate[0]][coordinate[1]] == player_id

        def _get_neighbors(home: list[int]) -> list:
            return [
                [home[0], home[1] + 1],
                [home[0] - 1, home[1] + 1],
                [home[0] - 1, home[1]],
                [home[0] - 1, home[1] - 1],
                [home[0], home[1] - 1],
            ]

        home = [0, 0]
        sequence = 0

        while home[0] < 6:
            if _check_match(player_id, home):
                sequence += 1

                neighbors = _get_neighbors(home)

                for neighbor in neighbors:
                    if not _is_in_bounds(neighbor) or not _check_match(
                        player_id, neighbor
                    ):
                        continue

                    sequence += 1
                    next = neighbor
                    direction = _get_direction(home, next)

                    while _is_in_bounds(next):
                        next = _increment(next, direction)
                        if _check_match(player_id, next):
                            sequence += 1
                        else:
                            sequence = 0

                        if sequence > 3:
                            return True

            home = _advance_home(home)

        return False
