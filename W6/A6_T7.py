lower = "abcdefghijklmnopqrstuvwxyz"
upper = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

Location = ["home", "Galba's palace", "Otho's palace", "Vitellius' palace", "Vespasian's palace"]

def rot13(current_cipher):
    Row = current_cipher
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
    new_Row = ''.join(new_Row)
    return new_Row


def readPlayerProgression():
    file = open("player_progress.txt", "r")
    player_progression = []
    while True:
        line = file.readline()
        if line == "":
            break
        else:
            player_progression = line.strip().split(";")
    file.close()
    return player_progression

player_progression = readPlayerProgression()
current_location_index = player_progression[0]
next_location_index = player_progression[1]
current_cipher = player_progression[2]
current_decipher = rot13(current_cipher)

def main():
    print("Travel starting.")
    print(f"Currently at {Location[int(current_location_index)]}.")
    print(f"Travelling to {Location[int(next_location_index)]}...")
    print(f"...Arriving to the {Location[int(next_location_index)]}.")
    print(f"Passing the guard at the entrance.")
    print(f'"{current_decipher}!"')
    print("Ah, there it is! Seems cryptic.")

main()