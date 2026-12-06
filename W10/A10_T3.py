########################################################
# Task A10_T3
# Developer Darpan Bhandari
# Date 2026-12-06
########################################################
import sys

def readValues(PFilename: str, PValues: list[int]) -> None:
    PValues.clear()
    try:
        Filehandle = open(PFilename, 'r', encoding="UTF-8")
        while True:
            Line = Filehandle.readline()
            if (len(Line) == 0): # File ends
                break
            Row = Line.rstrip('\n')
            if (Row == ""): # Empty row
                continue
            PValues.append(int(Row))
        Filehandle.close()
    except Exception:
        print("Couldn't read file '{}'.".format(PFilename))
        sys.exit(1)
    return None

def displayValues(PValues: list[int]) -> None:
    Parts = []
    for Value in PValues:
        Parts.append(str(Value))
    print(", ".join(Parts))
    return None

def bubbleSort(PValues: list[int], PAsc: bool = True) -> None:
    Length = len(PValues)
    for Iteration in range(Length - 1):
        Swapped = False
        Remaining = Length - Iteration - 1
        for i in range(Remaining):
            if PAsc:
                WrongOrder = PValues[i] > PValues[i + 1]
            else:
                WrongOrder = PValues[i] < PValues[i + 1]
            if WrongOrder:
                # Swap neighbours in place
                Temp = PValues[i]
                PValues[i] = PValues[i + 1]
                PValues[i + 1] = Temp
                Swapped = True
        if not Swapped: # Already sorted
            break
    return None

def main() -> None:
    # 1. Initialize
    Values: list[int] = []
    Filename = ""
    # 2. Operate
    print("Program starting.")
    if (len(sys.argv) == 2):
        Filename = sys.argv[1]
        print("The filename '{}' was passed via CLI.".format(Filename))
    else:
        Filename = input("Insert filename: ")
    readValues(Filename, Values)
    print("Raw '{}' -> ".format(Filename), end='')
    displayValues(Values)
    bubbleSort(Values)
    print("Ascending '{}' -> ".format(Filename), end='')
    displayValues(Values)
    bubbleSort(Values, PAsc=False) # DESCending order
    print("Descending '{}' -> ".format(Filename), end='')
    displayValues(Values)
    # 3. Cleanup
    Values.clear()
    print("Program ending.")
    return None

main()
