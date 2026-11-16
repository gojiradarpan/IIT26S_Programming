lower = "abcdefghijklmnopqrstuvwxyz"
upper = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

def askRows():
    print("Collecting plain text rows for ciphering.")
    Row = []
    while True:
        row = input("Insert row(empty stops): ")
        if row == "":
            break
        Row.append(row)
    return Row

def rot13():
    Row = askRows()
    new_Row = []
    for row in Row:
        new_row = ""
        for char in row:
            if char in lower:
                char_index = lower.index(char)
                new_char = lower[(char_index + 13) % 26]
                new_row += new_char
            elif char in upper:
                char_index = upper.index(char)
                new_char = upper[(char_index + 13) % 26]
                new_row += new_char
            else:
                new_row += char
        new_Row.append(new_row)
    return new_Row

def writeFile(filename):
    file = open(filename, "w")
    new_Row = rot13()
    for row in new_Row:
        file.write(row+"\n")
    file.close()



def main():
    print("Program starting.\n")
    filename = input("Insert filename: ")
    writeFile(filename)


main()
