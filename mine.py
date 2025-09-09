class Mine:
    """
    Represents a single cell in the Minesweeper game.

    Attributes:
        _revealed (bool): Whether the cell has been revealed.
        _mine (bool): Whether the cell contains a mine.
        _display_value (str): Character representing the cell for display.
        _mines_around (int): Number of adjacent mines.
    """

    def __init__(self):
        """
        Initializes a Mine object with default values:
        not revealed, no mine, default display '*', 0 adjacent mines.
        """
        self._revealed: bool = False
        self._mine: bool = False
        self._display_value: str = '*'
        self._mines_around: int = 0

    def set_mine(self):
        """Places a mine in this cell."""
        self._mine = True

    def check_for_mine(self) -> bool:
        """Checks if the cell contains a mine."""
        return self._mine

    def poke(self) -> str:
        """
        Reveals the cell and returns its display value.
        """
        self._revealed = True
        return self.show_field()

    def show_field(self) -> str:
        """
        Returns the character to display for this cell based on its state.
        """
        if not self._revealed:
            return self._display_value

        if self._mine:
            self._display_value = 'o'
        elif self._mines_around == 0:
            self._display_value = '_'
        else:
            self._display_value = str(self._mines_around)

        return self._display_value

    def set_mines_around(self, number: int):
        """Sets the number of mines surrounding this cell."""
        self._mines_around = number

    def get_revealed(self) -> bool:
        """Checks if the cell has been revealed."""
        return self._revealed
