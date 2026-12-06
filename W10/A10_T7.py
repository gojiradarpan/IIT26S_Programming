########################################################
# Task A10_T7
# Developer Darpan Bhandari
# Date 2026-12-06
########################################################
"""
Numbers:
0 - zero nearby mines
1-8 - amount of nearby mines
9 - mine
"""
import random
random.seed(1234)

MINE = 9

def layMines(PMineField: list[list[int]], PMines: int):
    # Randomly places mines to the PMineField
    Rows = len(PMineField)
    Cols = len(PMineField[0])
    if PMines > Rows * Cols: # Can't place more mines than tiles
        PMines = Rows * Cols
    Placed = 0
    while Placed < PMines:
        Row = random.randint(0, Rows - 1)
        Col = random.randint(0, Cols - 1)
        if PMineField[Row][Col] != MINE: # Skip tiles that already have a mine
            PMineField[Row][Col] = MINE
            Placed += 1
    return None

def calculateNearbys(PMineField: list[list[int]]) -> None:
    # Calculates nearby mines for each tile that is not a mine
    Rows = len(PMineField)
    for Row in range(Rows):
        Cols = len(PMineField[Row])
        for Col in range(Cols):
            if PMineField[Row][Col] == MINE:
                continue
            Count = 0
            # Check all 8 neighbours
            for RowOffset in (-1, 0, 1):
                for ColOffset in (-1, 0, 1):
                    if RowOffset == 0 and ColOffset == 0:
                        continue # The tile itself
                    NearRow = Row + RowOffset
                    NearCol = Col + ColOffset
                    if 0 <= NearRow < Rows and 0 <= NearCol < Cols:
                        if PMineField[NearRow][NearCol] == MINE:
                            Count += 1
            PMineField[Row][Col] = Count
    return None

def generateMinefield(
        PMineField: list[list[int]],
        PRows: int,
        PCols: int,
        PMines: int) -> None:
    # 1. Clear 2D-Matrix
    PMineField.clear()
    # 2. Initialize with zeros
    for i in range(PRows):
        PMineField.append([])
        for _ in range(PCols):
            PMineField[i].append(0)
    # 3. Lay mines
    layMines(PMineField, PMines)
    # 4. Calculate nearbys
    calculateNearbys(PMineField)
    return None

def showOptions() -> None:
    print("Options:")
    print("1 - Generate minesweeper board")
    print("2 - Show generated board")
    print("3 - Save generated board")
    print("0 - Exit")
    return None

def showBoard(PMineField: list[list[int]]) -> None:
    for Row in PMineField:
        print(Row)
    return None

def saveBoard(PFilename: str, PMineField: list[list[int]]) -> None:
    try:
        Filehandle = open(PFilename, 'w', encoding="UTF-8")
        for Row in PMineField:
            Parts = []
            for Value in Row:
                Parts.append(str(Value))
            Filehandle.write(",".join(Parts) + '\n')
        Filehandle.close()
    except Exception:
        print("Couldn't save file '{}'.".format(PFilename))
    return None

def main() -> None:
    # 1. Initialize
    MineField: list[list[int]] = []
    Choice = -1
    # 2. Operate
    print("Program starting.")
    while Choice != 0:
        showOptions()
        Choice = int(input("Your choice: "))
        if Choice == 1:
            Rows = int(input("Insert rows: "))
            Cols = int(input("Insert columns: "))
            Mines = int(input("Insert mines: "))
            generateMinefield(MineField, Rows, Cols, Mines)
        elif Choice == 2:
            if len(MineField) == 0:
                print("No board generated yet.")
            else:
                showBoard(MineField)
        elif Choice == 3:
            if len(MineField) == 0:
                print("No board generated yet.")
            else:
                Filename = input("Insert filename: ")
                saveBoard(Filename, MineField)
        elif Choice == 0:
            print("Exiting program.")
        else:
            print("Unknown option!")
        print()
    # 3. Cleanup
    MineField.clear()
    print("Program ending.")
    return None

main()
