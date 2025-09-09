# Minesweeper

Python implementation of the classic **Minesweeper** game.
This console-based version allows you to play interactively, revealing cells, avoiding mines, and uncovering blank spaces and numbers.

## Features

* Interactive console gameplay
* Configurable board size and number of mines
* Iterative blank-cell reveal (works for large boards, avoids recursion errors)
* Shows numbers for adjacent mines
* Marks mines when revealed
* Input validation to prevent invalid coordinates

## Installation

1. Clone this repository:

```bash
git clone <your-repo-url>
cd Minesweeper
```

2. Ensure you have **Python 3.x** installed.

## Usage

Run the main game file:

```bash
python main.py
```

You will be prompted to enter row and column numbers to reveal a cell.
The game ends when you hit a mine or reveal all safe cells.

## File Structure

* `mine.py` → Defines a single cell of the board, with mine and number logic.
* `minesweeper.py` → Contains the main Minesweeper class with board logic and gameplay.
* `main.py` → Example script to start the game.

## Example

```
Enter coordinates [row][column]:
row: 0
column: 0
```

The board updates in the console showing revealed cells, numbers, and mines.

## Notes

* Works for large boards (e.g., 100x100) without recursion errors.
* All output is displayed in the console; no GUI is required.
* The game is a **learning project** and can be extended with additional features such as flags or timer.

## License

This project is for educational purposes.

