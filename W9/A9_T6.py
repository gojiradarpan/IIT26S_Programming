########################################################
# Task A9_T6
# Developer Darpan Bhandari
# Date 2026-12-05
########################################################

import sys

def show_options():
    print("Options:")
    print("1 - Insert line")
    print("2 - Save lines")
    print("0 - Exit")

def saveLines(lines):
    filename = input("Insert filename: ")
    with open(filename, "w", encoding="UTF-8") as file:
        file.writelines(lines)

def ask_user():
    Text = []
    try:
        while True:
            show_options()
            choice = input("Your choice: ")
            if choice == "0":
                break
            elif choice == "1":
                text = input("Insert text: ")
                Text.append(text + "\n")
            elif choice == "2":
                saveLines(Text)
            else:
                print("Unknown option.")
    except KeyboardInterrupt:
        if len(Text) == 0:
            print("Closing suddenly.")
            print("Program ending.")
            sys.exit()
        else:
            print("Keyboard interrupt and unsaved progress!")
            save_file = input("Save before quit(y/n)?: ")
            if save_file == "y":
                saveLines(Text)
            else:
                pass


def main():
    print("Program starting.")
    ask_user()
    print("Program ending.")

if __name__ == "__main__":
    main()