from svgwrite import Drawing
from svgwrite.shapes import Rect, Circle


def drawSquare(PDwg: Drawing) -> None:
    print("Insert square")
    Left = int(input("- Left edge position: "))
    Top = int(input("- Top edge position: "))
    Side = int(input("- Side length: "))
    Fill = input("- Fill color: ")
    Stroke = input("- Stroke color: ")
    PDwg.add(Rect(insert=(Left, Top), size=(Side, Side), fill=Fill, stroke=Stroke))
    return None


def drawCircle(PDwg: Drawing) -> None:
    print("Insert circle")
    CenterX = int(input("- Center X coord: "))
    CenterY = int(input("- Center Y coord: "))
    Radius = int(input("- Radius: "))
    Fill = input("- Fill color: ")
    Stroke = input("- Stroke color: ")
    PDwg.add(Circle(center=(CenterX, CenterY), r=Radius, fill=Fill, stroke=Stroke))
    return None


def saveSvg(PDwg: Drawing) -> None:
    Filename = input("Insert filename: ")
    print(f'Saving file to "{Filename}"')
    Answer = input("Proceed (y/n)?: ")
    if Answer == "y":
        PDwg.filename = Filename           # tell the drawing which file to save to
        PDwg.save(pretty=True, indent=2)   # pretty format, 2-space indentation, indent=2 optional, indent=2 is default when pretty=True
        print("Vector saved successfully!")
    else:
        print("Saving cancelled.")
    return None