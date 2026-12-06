########################################################
# Task A10_T1
# Developer Darpan Bhandari
# Date 2026-12-06
########################################################
import sys

def readValues(PFilename: str, PValues: list[str]) -> None:
    PValues.clear()
    try:
        Filehandle = open(PFilename, 'r', encoding="UTF-8")
        while True:
            Line = Filehandle.readline()
            if (len(Line) == 0): # File ends
                break
            Row = Line.rstrip('\n') # Remove newline
            if (Row == ""): # Ignore empty rows
                continue
            PValues.append(Row)
        Filehandle.close()
    except Exception:
        print("Couldn't read file '{}'.".format(PFilename))
        sys.exit(1)
    return None

def displayVertically(PValues: list[str]) -> None:
    print("# --- Vertically --- #")
    for Value in PValues:
        print(Value)
    print("# --- Vertically --- #")
    return None

def displayHorizontally(PValues: list[str]) -> None:
    print("# --- Horizontally --- #")
    print(", ".join(PValues))
    print("# --- Horizontally --- #")
    return None

def main() -> None:
    # 1. Initialize
    Values: list[str] = []
    # 2. Operate
    print("Program starting.")
    Filename = input("Insert filename: ")
    readValues(Filename, Values)
    displayVertically(Values)
    displayHorizontally(Values)
    # 3. Cleanup
    Values.clear()
    print("Program ending.")
    return None

main()
