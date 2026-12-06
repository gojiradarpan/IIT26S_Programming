########################################################
# Task A10_T6
# Developer Darpan Bhandari
# Date 2026-12-06
########################################################
import copy
import sys
import time
from typing import Callable

def showOptions() -> None:
    print("Options:")
    print("1 - Read dataset values")
    print("2 - Measure speeds")
    print("3 - Save results")
    print("0 - Exit")
    return None

def readValues(PFilename: str, PValues: list[int]) -> None:
    # clear values list to ensure no duplicate data (reading twice)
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

def bubbleSort(PNums: list[int]) -> list[int]:
    # https://en.wikipedia.org/wiki/Bubble_sort
    Length = len(PNums)
    for Iteration in range(Length - 1):
        Swapped = False
        for i in range(Length - Iteration - 1):
            if PNums[i] > PNums[i + 1]:
                Temp = PNums[i]
                PNums[i] = PNums[i + 1]
                PNums[i + 1] = Temp
                Swapped = True
        if not Swapped:
            break
    return PNums

def partition(PNums: list[int], PLow: int, PHigh: int) -> int:
    Pivot = PNums[PHigh] # Last element as pivot
    i = PLow - 1
    for j in range(PLow, PHigh):
        if PNums[j] <= Pivot:
            i += 1
            Temp = PNums[i]
            PNums[i] = PNums[j]
            PNums[j] = Temp
    Temp = PNums[i + 1]
    PNums[i + 1] = PNums[PHigh]
    PNums[PHigh] = Temp
    return i + 1

def quickSortRange(PNums: list[int], PLow: int, PHigh: int) -> None:
    if PLow < PHigh:
        PivotIndex = partition(PNums, PLow, PHigh)
        quickSortRange(PNums, PLow, PivotIndex - 1)
        quickSortRange(PNums, PivotIndex + 1, PHigh)
    return None

def quickSort(PNums: list[int]) -> list[int]:
    # https://en.wikipedia.org/wiki/Quicksort
    quickSortRange(PNums, 0, len(PNums) - 1)
    return PNums

def measureSortingTime(PSortingAlgorithm: Callable, PArr: list[int]) -> int:
    StartTime = time.perf_counter_ns()
    PSortingAlgorithm(PArr) # param is function
    EndTime = time.perf_counter_ns()
    ElapsedTime = EndTime - StartTime
    return ElapsedTime

def measureSpeeds(PFilename: str, PValues: list[int], PResults: list[str]) -> None:
    PResults.clear()
    BuiltinSortedTimeNs = measureSortingTime(sorted, copy.deepcopy(PValues))
    BubbleSortTimeNs = measureSortingTime(bubbleSort, copy.deepcopy(PValues))
    QuickSortTimeNs = measureSortingTime(quickSort, copy.deepcopy(PValues))
    PResults.append("Measured speeds for dataset '{}':".format(PFilename))
    PResults.append(" - Built-in sorted {} ns".format(BuiltinSortedTimeNs))
    PResults.append(" - Buble sort {} ns".format(BubbleSortTimeNs))
    PResults.append(" - Quick sort {} ns".format(QuickSortTimeNs))
    for Row in PResults:
        print(Row)
    return None

def saveResults(PFilename: str, PResults: list[str]) -> None:
    try:
        Filehandle = open(PFilename, 'w', encoding="UTF-8")
        for Row in PResults:
            Filehandle.write(Row + '\n')
        Filehandle.close()
    except Exception:
        print("Couldn't save file '{}'.".format(PFilename))
    return None

def main() -> None:
    # 1. Initialize
    Values: list[int] = []
    Results: list[str] = []
    Filename = ""
    Choice = -1
    # 2. Operate
    print("Program starting.")
    while Choice != 0:
        showOptions()
        Choice = int(input("Your choice: "))
        if Choice == 1:
            Filename = input("Insert dataset filename: ")
            readValues(Filename, Values)
        elif Choice == 2:
            if len(Values) == 0:
                print("No dataset values. Read a dataset first.")
            else:
                measureSpeeds(Filename, Values, Results)
        elif Choice == 3:
            if len(Results) == 0:
                print("No results. Measure speeds first.")
            else:
                ResultsFilename = input("Insert results filename: ")
                saveResults(ResultsFilename, Results)
        elif Choice == 0:
            print("Exiting program.")
        else:
            print("Unknown option!")
        print()
    # 3. Cleanup
    Values.clear()
    Results.clear()
    print("Program ending.")
    return None

main()
