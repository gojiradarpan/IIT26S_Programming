from datetime import datetime
import A8_T4_lib as lib


def showOptions() -> None:
    print("Options:")
    print("1 - Calculate amount of timestamps during year")
    print("2 - Calculate amount of timestamps during month")
    print("3 - Calculate amount of timestamps during weekday")
    print("0 - Exit")
    return None


def main() -> None:
    print("Program starting.")
    Timestamps: list[datetime] = []
    Filename = input("Insert filename: ")
    lib.readTimestamps(Filename, Timestamps)

    while True:
        showOptions()
        Choice = input("Your choice: ")
        if Choice == "1":
            Year = int(input("Insert year: "))
            Amount = lib.calculateYears(Year, Timestamps)
            print(f"Amount of timestamps during year '{Year}' is {Amount}")
        elif Choice == "2":
            Month = input("Insert month: ")
            Amount = lib.calculateMonths(Month, Timestamps)
            print(f"Amount of timestamps during month '{Month}' is {Amount}")
        elif Choice == "3":
            Weekday = input("Insert weekday: ")
            Amount = lib.calculateWeekdays(Weekday, Timestamps)
            print(f"Amount of timestamps during weekday '{Weekday}' is {Amount}")
        elif Choice == "0":
            print("Exiting program.")
            break
        else:
            print("Unknown option!")
        print("")

    Timestamps.clear()
    print("")
    print("Program ending.")
    return None


if __name__ == "__main__":
    main()