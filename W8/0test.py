import math
from svgwrite import Drawing
from svgwrite.shapes import Polygon

# 1. The circle's details
centerX = 75
centerY = 75
radius = 60
numberOfPoints = 8

# 2. Calculate the points around the circle
points = []
for i in range(numberOfPoints):
    angle = 360 / numberOfPoints * i      # each point is 0.0036° further round
    x = centerX + radius * math.cos(math.radians(angle))
    y = centerY + radius * math.sin(math.radians(angle))
    points.append((round(x), round(y)))

print("Number of points:", len(points))
print("Different points:", len(set(points)))

# 3. Make the shape and save
circle = Polygon(points=points, fill="lightblue", stroke="gray")
dwg = Drawing("0test.svg")
dwg.add(circle)
dwg.save()
print("Saved 0test.svg")