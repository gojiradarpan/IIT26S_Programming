WEEKDAYS = ("Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturnday", "Sunday")

def readFile(PFilename: str, PRows: list[str]) -> None:
    print('Reading file "{}".'.format(PFilename))
    PRows.clear()
    filehandle = open(PFilename, "r", encoding="UTF-8")
    line = filehandle.readline()
    while True:
        line = filehandle.readline()
        if line == "":
            break
        if line == "\n":
            continue
        PRows.append(line.strip())              #PRows has csv data in list
    filehandle.close()
    return None

def analyseTimestamps(PRows: list[str], PResults: list[str]) -> None:
    print("Analysing timestamps.")
    WeekdayTimestampAmount: list[int] = [0, 0, 0, 0, 0, 0, 0]
    for i in range(len(PRows)):
        for j in range(len(WEEKDAYS)):
            if PRows[i].startswith(WEEKDAYS[j]):
                WeekdayTimestampAmount[j] += 1
    for i in range(len(WEEKDAYS)):
        PResults.append(f" - {WEEKDAYS[i]} {WeekdayTimestampAmount[i]} stamps")
    WeekdayTimestampAmount.clear()
    return None

def displayResults(PResults: list[str]) -> None:
    print("Displaying results.")
    print("### Timestamp analysis ###")
    for i in range(len(PResults)):
        print(PResults[i])
    print("### Timestamp analysis ###")
    return None

def main() -> None:
    print("Program starting.")
    PRows = []
    PResults = []
    PFilename = input("Insert filename: ")
    readFile(PFilename, PRows)
    analyseTimestamps(PRows, PResults)
    displayResults(PResults)
    print("Program ending.")
    PRows.clear()
    PResults.clear()
    return None

main()