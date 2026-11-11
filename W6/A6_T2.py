# print("Program starting.")
# first = input("Insert first name: ")
# last = input("Insert last name: ")
# filename = input("Insert filename: ")
# file = open(filename, "w")
# file.write(f"{first}\n")
# file.write(f"{last}\n")
# print("Program ending.")

def write(first, last, filename):
    file = open(filename, "w")
    file.write(f"{first}\n{last}\n")
    file.close()

def main():
    print("Program starting.")
    first = input("Insert first name: ")
    last = input("Insert last name: ")
    filename = input("Insert filename: ")
    write(first, last, filename)
    print("Program ending.")
main()