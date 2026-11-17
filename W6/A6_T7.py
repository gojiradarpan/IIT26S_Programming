LOWER_ALPHABETS = "abcdefghijklmnopqrstuvwxyz"
UPPER_ALPHABETS = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

PlaceNames = ["home", "Galba's palace", "Otho's palace", "Vitellius' palace", "Vespasian's palace"]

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

def readPlayerProgress():
    file = open("player_progress.txt", "r")
    lines = file.readlines()
    file.close()
    return lines[-1].strip().split(";")  # [-1] = the last line

player_progress = readPlayerProgress()
current_location_id = player_progress[0]
next_location_id = player_progress[1]
passphrase = player_progress[2]
plain_passphrase = rot13(passphrase)

def readCipheredMessage():
    file = open(f"{next_location_id}_{passphrase}.gkg", "r")
    lines = file.readlines()
    file.close()
    return lines[0], ''.join(lines[1:])  # line 1, and the rest of the message

def saveFile(FileName: str, Content: str, Mode: str):
    file = open(FileName, Mode)
    file.write(Content)
    file.close()

def main():
    print("Travel starting.")
    print(f"Currently at {PlaceNames[int(current_location_id)]}.")
    print(f"Travelling to {PlaceNames[int(next_location_id)]}...")
    print(f"...Arriving to the {PlaceNames[int(next_location_id)]}.")
    print(f"Passing the guard at the entrance.")
    print(f'"{plain_passphrase.capitalize()}!"')
    print("Looking for the message in the palace...")
    first_line, ciphered_message = readCipheredMessage()
    print("Ah, there it is! Seems cryptic.")
    saveFile("player_progress.txt", first_line.strip() + "\n", "a")
    print("[Game] Progress autosaved!")
    print("Deciphering Emperor's message...")
    saveFile(f"{next_location_id}-{plain_passphrase}.txt", rot13(ciphered_message), "w")
    print("Looks like I've got now the plain version copy of the Emperor's message.")
    print("Time to leave...")
    print("Travel ending.")

main()