from mine import Mine
import random


class Minesweeper:
    """
    A class to represent a Minesweeper game.

    Attributes:
        row (int): Number of rows in the board.
        column (int): Number of columns in the board.
        game_over (bool): Flag indicating if the game has ended.
        _board (list): 2D list containing Mine objects for each cell.
    """

    def __init__(self, row: int, col: int, mines: int):
        """
        Initializes the Minesweeper board, places mines, and calculates
        the number of adjacent mines for each cell.

        Args:
            row (int): Number of rows.
            col (int): Number of columns.
            mines (int): Total number of mines to place.
        """
        self.column: int = col
        self.row: int = row
        self.game_over: bool = False
        self._board: list = []

        for i in range(self.row):
            self._board.append([])
            for j in range(self.column):
                self._board[i].append(Mine())

        self.place_mines(mines)
        for i in range(self.row):
            for j in range(self.column):
                self._board[i][j].set_mines_around(self.count_mines(i, j))

    def print_board(self, game_over: bool):
        """
        Prints the current state of the board.
        Column and row headers are displayed.
        """
        cell_width = 2

        # Print column headers
        print(" " * (cell_width + 1), end="")
        for i in range(self.column):
            print(f"{i:{cell_width}}", end=" ")
        print()

        for i in range(self.row):
            # Print row header
            print(f"{i:{cell_width}}", end=" ")
            for j in range(self.column):
                cell = self._board[i][j]
                if game_over:
                    cell.poke()
                display = cell.show_field()
                print(f"{display:>{cell_width}}", end=" ")
            print()

    def place_mines(self, mines: int):
        """
        Randomly places mines on the board.

        Args:
            mines (int): Number of mines to place.
        """
        mine_set = set()
        max_index = self.row * self.column - 1

        while len(mine_set) < mines:
            rand = random.randint(0, max_index)
            mine_set.add(rand)

        for rand in mine_set:
            x = rand // self.column
            y = rand % self.column
            self._board[x][y].set_mine()

    def field_is_valid(self, row: int, col: int) -> bool:
        """Checks whether a given cell is within the board bounds."""
        return 0 <= row < self.row and 0 <= col < self.column

    def count_mines(self, row: int, col: int) -> int:
        """Counts the number of mines adjacent to a given cell."""
        counter = 0
        directions = [
            (1, 0), (1, 1), (0, 1), (1, -1),
            (0, -1), (-1, 0), (-1, 1), (-1, -1)
        ]
        for dr, dc in directions:
            r, c = row + dr, col + dc
            if self.field_is_valid(r, c) and self._board[r][c].check_for_mine():
                counter += 1
        return counter

    def reveal_blanks(self, row: int, col: int):
        """
        Iteratively reveals all connected blank cells ('_') and their neighbors.
        Uses a queue to avoid recursion errors on large boards.
        """
        queue = [(row, col)]
        visited = set()

        while queue:
            r, c = queue.pop(0)
            if not self.field_is_valid(r, c) or (r, c) in visited:
                continue

            visited.add((r, c))
            cell = self._board[r][c]
            val = cell.poke()

            if val == '_':
                directions = [
                    (1, 0), (1, 1), (0, 1), (1, -1),
                    (0, -1), (-1, 0), (-1, 1), (-1, -1)
                ]
                for dr, dc in directions:
                    nr, nc = r + dr, c + dc
                    if self.field_is_valid(nr, nc) and (nr, nc) not in visited:
                        queue.append((nr, nc))

    def play(self):
        """
        Starts the interactive Minesweeper game in the console.
        Players input coordinates until they hit a mine or clear the board.
        """
        steps = 0
        self.print_board(self.game_over)

        while not self.game_over:
            print("Enter coordinates [row][column]:")
            try:
                x = int(input("row: "))
                y = int(input("column: "))
            except ValueError:
                print("Invalid input. Please enter integer values.")
                continue

            while not self.field_is_valid(x, y):
                print("Invalid coordinates. Enter again [row][column]:")
                try:
                    x = int(input("row: "))
                    y = int(input("column: "))
                except ValueError:
                    print("Invalid input. Please enter integer values.")
                    continue

            if self._board[x][y].get_revealed():
                print("Field already revealed.")
            else:
                result = self._board[x][y].poke()
                if result == 'o':
                    print("Game Over! :(")
                    print(f"Number of steps: {steps}")
                    self.game_over = True
                elif result == '_':
                    self.reveal_blanks(x, y)
                else:
                    steps += 1

            self.print_board(self.game_over)
