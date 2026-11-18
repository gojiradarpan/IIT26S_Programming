def collectInteger() -> list[int]:
    print("Collect positive integers.")
    Integers = []
    while True:
        integer = int(input("Insert positive integer(negative stops): "))
        if integer < 0:
            print("Stopped collecting positive integers.")
            break
        else:
            Integers.append(integer)
    return Integers

def displayInteger(Integers: list[int]) -> None:
    if len(Integers) == 0:
            print("No integers to display.")
    else:
        print(f"Displaying {len(Integers)} integers:")
        index = 0
        for integer in Integers:
            print(f"- Index {index} => Ordinal {index+1} => Integer {integer}")
            index += 1

def main() -> None:
    print("Program starting.")
    Integers = collectInteger()
    displayInteger(Integers)
    print("Program ending.")

main()