def collectData():
    Data = input("Insert comma separated integers: ")
    Data = Data.split(",")
    return Data

def validiateData(Data):
    Integers = []
    InvalidValue = []
    for data in Data:
        if data.isdigit():
            Integers.append(int(data))
        else:
            InvalidValue.append(data)
    return Integers, InvalidValue

def parityCheck(Integers):
    if sum(Integers) % 2 == 0:
        parity = "even"
    else:
        parity = "odd"
    return parity

def displayResult(Data, Integers, InvalidValue, parity):
    if len(Integers) < 1:
        print("No values to analyse.")
    else:
        if InvalidValue != []:
            for value in InvalidValue:
                print(f"Invalid value '{value}' detected.")
        if len(Integers) > 0:
                    print(f"There are {len(Integers)} integers in the list.")
        print(f"Sum of integers is {sum(Integers)} and it's {parity}")

def main() -> None:
    print("Program starting.")

    Data = collectData()
    Integers, InvalidValue = validiateData(Data)

    parity = parityCheck(Integers)
    displayResult(Data, Integers, InvalidValue, parity)
    print("Program ending.")

main()