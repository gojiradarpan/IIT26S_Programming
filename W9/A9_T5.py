########################################################
# Task A9_T5
# Developer Darpan Bhandari
# Date 2026-12-05
########################################################


MINIMUM_RGB_VALUE = 0
MAXIMUM_RGB_VALUE = 255

COLORS = ["red", "green", "blue"]

def print_error_message():
    print("Couldn't perform the designed task due to the invalid input values.")


def ask_value():   
    try:
        RGB_VALUE = []
        for i in range(len(COLORS)):
            text = input(f"Insert {COLORS[i]}: ")
            try:
                rgb = int(text)
            except ValueError:
                print(f"\"{text}\" is non-numeric value.")
                raise ValueError
            RGB_VALUE.append(rgb)
            if rgb < MINIMUM_RGB_VALUE or rgb > MAXIMUM_RGB_VALUE:
                print(f"Value \"{rgb}\" is out of the range 0-255.") 
                raise ValueError
        return RGB_VALUE          
    except ValueError:
        print_error_message()

def show_rgb_details(Value):
    print("RGB Details:")
    i = 0
    for value in Value:
        print(f"- {COLORS[i].capitalize()} {value}")
        i+=1
    print(f"- Hex #{Value[0]:02x}{Value[1]:02x}{Value[2]:02x}")
    print(f"- R-byte(base-2): {Value[0]:08b}")
    print(f"- G-byte(base-2): {Value[1]:08b}")
    print(f"- B-byte(base-2): {Value[2]:08b}")

def main():
    print("Program starting.")
    RGB_VALUE = ask_value()
    if RGB_VALUE is not None:
        show_rgb_details(RGB_VALUE)
    print("Program ending.")

if __name__ == "__main__":
    main()