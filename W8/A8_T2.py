import A8_T2_calculatorLibrary


def showOptions() -> None:
    print("Options:")
    print("1 - Add")
    print("2 - Subtract")
    print("3 - Multiply")
    print("4 - Divide")
    print("0 - Exit")
    return None


def askChoice() -> int:
    choice = int(input("Your choice: "))
    return choice


def askValue(PPrompt: str) -> float:
    value = float(input(PPrompt))
    return value


def main() -> None:
    print("Program starting.")
    while True:
        showOptions()
        choice = askChoice()

        if choice == 1:
            a = askValue("Insert first addend value: ")
            b = askValue("Insert second addend value: ")
            result = A8_T2_calculatorLibrary.add(a, b)
            print(f"{a} + {b} = {result}")
        elif choice == 2:
            a = askValue("Insert minuend value: ")
            b = askValue("Insert subtrahend value: ")
            result = A8_T2_calculatorLibrary.subtract(a, b)
            print(f"{a} - {b} = {result}")
        elif choice == 3:
            a = askValue("Insert multiplicand value: ")
            b = askValue("Insert multiplier value: ")
            result = A8_T2_calculatorLibrary.multiply(a, b)
            print(f"{a} * {b} = {result}")
        elif choice == 4:
            a = askValue("Insert dividend value: ")
            b = askValue("Insert divisor value: ")
            result = A8_T2_calculatorLibrary.divide(a, b)
            print(f"{a} / {b} = {result}")
        elif choice == 0:
            print("Exiting program.")
            break
        else:
            print("Unknown option.")

        print()

    print()
    print("Program ending.")
    return None


main()