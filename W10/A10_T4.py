########################################################
# Task A10_T4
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

def merge(PLeft: list[int], PRight: list[int], PMerge: list[int], PAsc: bool = True) -> None:
    # Merge two sorted lists into PMerge (in place)
    i = 0 # index in left
    j = 0 # index in right
    k = 0 # index in merge
    while i < len(PLeft) and j < len(PRight):
        if (PAsc and PLeft[i] <= PRight[j]) or (not PAsc and PLeft[i] >= PRight[j]):
            PMerge[k] = PLeft[i]
            i += 1
        else:
            PMerge[k] = PRight[j]
            j += 1
        k += 1
    # Append remaining elements
    while i < len(PLeft):
        PMerge[k] = PLeft[i]
        i += 1
        k += 1
    while j < len(PRight):
        PMerge[k] = PRight[j]
        j += 1
        k += 1
    return None

def mergeSort(PValues: list[int], PAsc: bool = True) -> None:
    # Sort PValues.
    # PAsc: in ascending order by default. False will sort in descending order.
    if len(PValues) <= 1:
        return None
    Mid = len(PValues) // 2
    Left = PValues[:Mid]
    Right = PValues[Mid:]
    mergeSort(Left, PAsc)
    mergeSort(Right, PAsc)
    merge(Left, Right, PValues, PAsc)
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
    mergeSort(Values)
    print("Ascending '{}' -> ".format(Filename), end='')
    displayValues(Values)
    mergeSort(Values, PAsc=False) # DESCending order
    print("Descending '{}' -> ".format(Filename), end='')
    displayValues(Values)
    # 3. Cleanup
    Values.clear()
    print("Program ending.")
    return None

if __name__ == "__main__":
    main()