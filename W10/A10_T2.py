########################################################
# Task A10_T2
# Developer Darpan Bhandari
# Date 2026-12-06
########################################################
import sys # for possible exit on errors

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

def sumOfValues(PValues: list[int]) -> int:
    Sum = 0
    for Value in PValues:
        Sum += Value
    return Sum

def productOfValues(PValues: list[int]) -> int:
    Product = 1
    for Value in PValues:
        Product *= Value
    return Product

def main() -> None:
    # 1. Initialize
    Values: list[int] = []
    # 2. Operate
    print("Program starting.")
    # 2.1 ask filename
    Filename = input("Insert filename: ")
    # 2.2 read values
    readValues(Filename, Values)
    # 2.3 calculate sum of values
    Sum = sumOfValues(Values)
    # 2.4 calculate product of values
    Product = productOfValues(Values)
    # 2.5 display results
    print("# --- Sum of numbers --- #")
    print(Sum)
    print("# --- Sum of numbers --- #")
    print("# --- Product of numbers --- #")
    print(Product)
    print("# --- Product of numbers --- #")
    # 3. Cleanup
    Values.clear()
    print("Program ending.")
    return None

main()
