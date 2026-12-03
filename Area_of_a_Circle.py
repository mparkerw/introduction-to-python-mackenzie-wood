from math import pi

def circle_area(r):
    """Return the Area of a Circle"""
    r = float(r)
    return r ** 2 * pi

#radius = circle_area(input("Input the Radius"))
values = [1, 2.5]

for value in values:
    radius = circle_area(value)
    print(f"Area: {radius:.2f}")