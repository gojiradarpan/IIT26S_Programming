def showPositiveIntegers():
    print("Collect positive integers.")
    Integers = []
    count = 0
    while True:
        integer = int(input("Insert positive integer(negative stops): "))
        if integer < 0:
            print("Stopped collecting positive integers.")
            break
        else:
            Integers.append(integer)
            count += 1
    if count == 0:
        print("No integers to display.")
    else:
        print(f"Displaying {count} integers:")
        index = 0
        ordinal = 1
        for integer in Integers:
            print(f"- Index {index} => Ordinal {ordinal} => Integer {integer}")
            index += 1
            ordinal += 1

def main():
    print("Program starting.")
    showPositiveIntegers()
    print("Program ending.")

main()