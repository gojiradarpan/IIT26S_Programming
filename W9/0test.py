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
    except ValueError:
        print_error_message()
    finally:
        return RGB_VALUE
        




def main():
    print("Program starting.")
    ask_value()

main()
print(ask_value())