from svgwrite import Drawing
from A8_T6_lib import drawSquare, drawCircle, saveSvg


def showOptions() -> None:
    print("Options:")
    print("1 - Draw square")
    print("2 - Draw circle")
    print("3 - Save svg")
    print("0 - Exit")
    return None


def main() -> None:
    print("Program starting.")
    Dwg = Drawing()

    while True:
        showOptions()
        Choice = input("Your choice: ")
        if Choice == "1":
            drawSquare(Dwg)
        elif Choice == "2":
            drawCircle(Dwg)
        elif Choice == "3":
            saveSvg(Dwg)
        elif Choice == "0":
            print("Exiting program.")
            print()
            break
        else:
            print("Unknown option!")
        print()

    # 3. Cleanup
    print("Program ending.")
    return None


main()