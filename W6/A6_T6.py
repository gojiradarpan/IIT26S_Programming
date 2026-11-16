LOWER_ALPHABETS = 'abcdefghijklmnopqrstuvwxyz'
UPPER_ALPHABETS = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'

def writeFile(Filename: str, Content: str) -> None:
    Filehandle = open(Filename, 'w', encoding="UTF-8")
    Filehandle.write(Content)
    Filehandle.close()
    return None

def askRows() -> str:
    print("Collecting plain text rows for ciphering.")
    Row = []
    while True:
        row = input("Insert row(empty stops): ")
        if row == "":
            break
        Row.append(row)
    return "\n".join(Row)

def shiftCharacter(Character: str, Alphabets: str, Shift: int = 13) -> str:
    char_number = Alphabets.index(Character)
    new_char = Alphabets[(char_number + Shift) % len(Alphabets)]
    return new_char

def rot13(Content: str) -> str:
    new_Row = ""
    for char in Content:
        if char in LOWER_ALPHABETS:
            new_Row += shiftCharacter(char, LOWER_ALPHABETS)
        elif char in UPPER_ALPHABETS:
            new_Row += shiftCharacter(char, UPPER_ALPHABETS)
        else:
            new_Row += char
    return new_Row

def main() -> None:
    print("Program starting.\n")
    Row = askRows()
    Cipher = rot13(Row)
    print("\n#### Ciphered text ####")
    print(Cipher)
    print("\n#### Ciphered text ####")
    Filename = input("Insert filename to save: ")
    if Filename == "":
        print("File name not defined.")
        print("Aborting save operation.")
    else:
        writeFile(Filename, Cipher)
        print("Ciphered text saved!")
    print("Program ending.")
    return None

if __name__ == "__main__":
    main()