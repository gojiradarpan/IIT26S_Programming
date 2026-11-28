from datetime import datetime

MONTHS = (
    "January",
    "February",
    "March",
    "April",
    "May",
    "June",
    "July",
    "August",
    "September",
    "October",
    "November",
    "December"
)

WEEKDAYS = (
    "Monday",
    "Tuesday",
    "Wednesday",
    "Thursday",
    "Friday",
    "Saturday",
    "Sunday"
)


def readTimestamps(PFilename: str, PTimestamps: list[datetime]) -> None:
    # Clear old data so a second read doesn't double the list
    PTimestamps.clear()
    Filehandle = open(PFilename, "r")
    for Line in Filehandle:
        Line = Line.strip()      # remove newline at the end
        if Line == "":           # skip empty lines (files end with one)
            continue
        # Line looks like: 2000-04-11T05:01
        Timestamp = datetime.strptime(Line, "%Y-%m-%dT%H:%M")
        PTimestamps.append(Timestamp)
    Filehandle.close()
    return None


def calculateYears(PYear: int, PTimestamps: list[datetime]) -> int:
    Amount = 0
    for Timestamp in PTimestamps:
        if Timestamp.year == PYear:
            Amount += 1
    return Amount


def calculateMonths(PMonth: str, PTimestamps: list[datetime]) -> int:
    Amount = 0
    for Timestamp in PTimestamps:
        # Timestamp.month is 1-12, list index is 0-11
        if MONTHS[Timestamp.month - 1] == PMonth:
            Amount += 1
    return Amount


def calculateWeekdays(PWeekday: str, PTimestamps: list[datetime]) -> int:
    Amount = 0
    for Timestamp in PTimestamps:
        # weekday() returns 0 for Monday ... 6 for Sunday
        if WEEKDAYS[Timestamp.weekday()] == PWeekday:
            Amount += 1
    return Amount