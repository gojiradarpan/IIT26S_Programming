from svgwrite import Drawing
from A8_T7_lib import drawSquare, drawCircle, drawHexagon, saveSvg


def showOptions() -> None:
    print("Options:")
    print("1 - Draw square")
    print("2 - Draw circle")
    print("3 - Draw hexagon")
    print("4 - Save svg")
    print("0 - Exit")
    return None


def main() -> None:
    # 1. Initialise
    print("Program starting.")
    Dwg = Drawing()

    # 2. Operate
    while True:
        showOptions()
        Choice = input("Your choice: ")
        if Choice == "1":
            drawSquare(Dwg)
        elif Choice == "2":
            drawCircle(Dwg)
        elif Choice == "3":
            drawHexagon(Dwg)
        elif Choice == "4":
            saveSvg(Dwg)
        elif Choice == "0":
            print("Exiting program.")
            break
        else:
            print("Unknown option!")
            print()

    # 3. Cleanup
    print("Program ending.")
    return None


if __name__ == "__main__":
    main()