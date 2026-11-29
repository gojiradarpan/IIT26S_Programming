import math
from svgwrite import Drawing
from svgwrite.shapes import Rect, Circle, Polygon


def drawSquare(PDwg: Drawing, left=None, top=None, sideLength=None, color=None, strokeColor=None) -> None:
    print("Insert square")
    # Only ask the user if the value was not given (the tests give the values, the menu doesn't)
    if left is None:
        left = int(input("- Left edge position: "))
    if top is None:
        top = int(input("- Top edge position: "))
    if sideLength is None:
        sideLength = int(input("- Side length: "))
    if color is None:
        color = input("- Fill color: ")
    if strokeColor is None:
        strokeColor = input("- Stroke color: ")
    PDwg.add(Rect(insert=(left, top), size=(sideLength, sideLength), fill=color, stroke=strokeColor))
    return None


def drawCircle(PDwg: Drawing, centerX=None, centerY=None, radius=None, color=None, stroke=None) -> None:
    print("Insert circle")
    if centerX is None:
        centerX = int(input("- Center X coord: "))
    if centerY is None:
        centerY = int(input("- Center Y coord: "))
    if radius is None:
        radius = int(input("- Radius: "))
    if color is None:
        color = input("- Fill color: ")
    if stroke is None:
        stroke = input("- Stroke color: ")
    PDwg.add(Circle(center=(centerX, centerY), r=radius, fill=color, stroke=stroke))
    return None


def drawHexagon(PDwg: Drawing, centerX=None, centerY=None, apothem=None, color=None, stroke=None) -> None:
    print("Insert hexagon details:")
    if centerX is None:
        centerX = int(input("Middle point X: "))
    if centerY is None:
        centerY = int(input("Middle point Y: "))
    if apothem is None:
        apothem = int(input("Apothem length: "))
    if color is None:
        color = input("Insert fill: ")
    if stroke is None:
        stroke = input("Insert stroke: ")

    # Circumradius R = r / cos(30°)  (center to corner)
    Circumradius = apothem / math.cos(math.radians(30))

    # Corner angles: 1 top right, then clockwise (y grows downward in SVG)
    Angles = [-60, 0, 60, 120, 180, 240]

    Points = []
    for Angle in Angles:
        X = centerX + Circumradius * math.cos(math.radians(Angle))
        Y = centerY + Circumradius * math.sin(math.radians(Angle))
        Points.append((round(X), round(Y)))   # round to integers before giving to Polygon

    PDwg.add(Polygon(points=Points, fill=color, stroke=stroke))
    print()
    return None


def saveSvg(PDwg: Drawing, filename=None) -> None:
    if filename is None:
        # Menu: ask for the filename and confirm with the user
        filename = input("Insert filename: ")
        print(f'Saving file to "{filename}"')
        Answer = input("Proceed (y/n)?: ")
        if Answer != "y":
            print("Saving cancelled.")
            return None
    PDwg.filename = filename           # tell the drawing which file to save to
    PDwg.save(pretty=True, indent=2)   # pretty format, 2-space indentation, indent=2 oprional
    print("Vector saved successfully!")
    print()
    return None