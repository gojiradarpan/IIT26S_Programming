def readValues(PFilename: str) -> list[float]:
    Values = []
    Filehandle = open(PFilename, "r")
    for Row in Filehandle:
        if Row == "\n":
            continue
        Values.append(float(Row))
    Filehandle.close()
    return Values


def calculateSum(PValues: list[float]) -> float:
    Total = 0.0
    for Value in PValues:
        Total += Value
    return round(Total, 1)


def calculateAverage(PValues: list[float]) -> float:
    if len(PValues) == 0:
        return 0.0
    Total = 0.0
    for Value in PValues:
        Total += Value
    Average = Total / len(PValues)
    return round(Average, 1)


def showOptions() -> None:
    print("Options:")
    print("1 - Read values")
    print("2 - Amount of values")
    print("3 - Calculate sum of values")
    print("4 - Calculate average of values")
    print("0 - Exit")
    return None


def main() -> None:
    print("Program starting.")
    Values = []
    while True:
        showOptions()
        Choice = input("Your choice: ")
        if Choice == "1":
            Filename = input("Insert filename: ")
            Values = readValues(Filename)
        elif Choice == "2":
            print("Amount of values", len(Values))
        elif Choice == "3":
            print("Sum of values", calculateSum(Values))
        elif Choice == "4":
            print("Average of values", calculateAverage(Values))
        elif Choice == "0":
            print("Exiting program.")
            print("")
            break
        else:
            print("Unknown option!")
        print("")
    print("Program ending.")
    return None


if __name__ == "__main__":
    main()