# Enigma machine (3 rotors + 1 reflector, no plugboard)

ALPHABET = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

def read_config(filename):
    rotors = []
    reflector = ""
    file = open(filename, "r")
    for line in file:
        line = line.strip()
        if line == "":
            continue
        name, letters = line.split(":")
        if name.startswith("Rotor"):
            rotors.append(letters)
        elif name == "Reflector":
            reflector = letters
    file.close()
    return rotors, reflector

def ask_plugs():
    input("Insert plugs (y/n)?: ")
    print("No extra plugs inserted.")

def rotate(positions):
    positions[0] += 1
    if positions[0] == 26:
        positions[0] = 0
        positions[1] += 1
    if positions[1] == 26:
        positions[1] = 0
        positions[2] += 1
    if positions[2] == 26:
        positions[2] = 0

def forward_pass(letter, rotors, positions):
    for i in range(3):
        rotor = rotors[i]
        position = positions[i]
        offset = (ALPHABET.index(letter) + position) % 26
        shifted = ALPHABET[offset]
        letter = ALPHABET[(rotor.index(shifted) - position) % 26]
    return letter

def reflect(letter, reflector):
    return reflector[ALPHABET.index(letter)]

def reverse_pass(letter, rotors, positions):
    for i in range(2, -1, -1):
        rotor = rotors[i]
        position = positions[i]
        wired = rotor[(ALPHABET.index(letter) + position) % 26]
        letter = ALPHABET[(ALPHABET.index(wired) - position) % 26]
    return letter

def scramble(letter, rotors, reflector, positions):
    rotate(positions)
    letter = forward_pass(letter, rotors, positions)
    letter = reflect(letter, reflector)
    letter = reverse_pass(letter, rotors, positions)
    return letter

def convert_row(row, rotors, reflector):
    positions = [0, 0, 0]
    result = ""
    for char in row:
        if char in ALPHABET:
            new_char = scramble(char, rotors, reflector, positions)
        else:
            new_char = char
        print(f'Character "{char}" illuminated as "{new_char}"')
        result += new_char
    return result

def main():
    filename = input("Insert config(filename): ")
    rotors, reflector = read_config(filename)
    ask_plugs()
    print("Enigma initialized.")
    print()

    while True:
        row = input("Insert row (empty stops): ")
        if row == "":
            print()
            print("Enigma closing.")
            break
        converted = convert_row(row, rotors, reflector)
        print(f'Converted row - "{converted}".')
        print()

main()