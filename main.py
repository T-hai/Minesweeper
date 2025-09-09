from minesweeper import Minesweeper


def main():
    print("Starting new game:")
    row = int(input("No. of rows: "))
    col = int(input("No. of columns: "))
    mines = int(input("No. of mines: "))
    new_game = Minesweeper(row, col, mines)
    new_game.play()


if __name__ == "__main__":
    main()
