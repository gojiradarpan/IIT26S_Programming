# print("Program starting.")
# print("This program can read a file.")
# filename = input("Insert filename: ")
# print(f'#### START "{filename}" ####')
# file = open(filename, "r")
# while True:
#     line = file.readline()
#     if len(line) == 0:
#         break
#     print(line, end="")
# file.close()
# print(f'\n#### END "{filename}" ####')
# print("Program ending.")

def readLine(filename):
    file = open(filename, "r")
    while True:
        line = file.readline()
        if len(line) == 0:
            break
        print(line, end="")
    file.close()

def main():
    print("Program starting.")
    print("This program can read a file.")
    filename = input("Insert filename: ")
    print(f'#### START "{filename}" ####')
    readLine(filename)
    print(f'\n#### END "{filename}" ####')
main()