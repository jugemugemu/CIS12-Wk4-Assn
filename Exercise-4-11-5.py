import turtle
from math import pi, sqrt, cos, radians

"""PUT YOUR FUNCTIONS HERE"""
def draw_polyline(t, sides, length, angle):  # This is really generalized and flexible now.
    """Draws line segments with the given length and angle between them.

    sides: integer number of line segments
    length: length of the line segments
    angle: angle between segments (in degrees)
    """
    for _ in range(sides):
        t.forward(length)
        t.left(angle)

def draw_arc(t, radius, angle):  # Similar to circle, but can do fractional circles.
    arc_length = 2 * pi * radius * angle / 360  # Here we calculate how much of the arc of a circle to draw.
    n = 30  # We fix the segments to 30 still, but this is 30 segments per arc, so smaller arcs will appear smoother.
    length = arc_length / n
    step_angle = angle / n  # Since we are covering a fraction of the arc of a circle, we need smaller angles too.
    draw_polyline(t, n, length, step_angle)  # And now we approximate the arc with polyline.

def draw_petal(t, petal_length, petals):
    """
    Draws a petal using two arcs, designed for flowers with no overlap.

    :param t: the turtle
    :param petal_length: length of the petal from center to tip
    :param petals: determines arc_angle and therefore thickness of the petal
    """
    arc_angle = 360 / petals
    arc_angle_rads = radians(arc_angle)
    return_angle = (petals - 2) / petals * 180 # point turtle from end of first arc to start of second arc
    # derive the radius based off petal_length (secant line) and arc_angle using law of cosines
    # c**2 = a**2 + b**2 - 2*a*b*cos(C), where c is petal_length, a and b is radius, and C is arc_angle. Solving for radius
    radius = sqrt(petal_length**2 / (2 * (1 - cos(arc_angle_rads))))

    draw_arc(t, radius, arc_angle)
    t.left(return_angle)
    draw_arc(t, radius, arc_angle)
    t.left(return_angle) # Resets turtle orientation to face right

def draw_flower(t, petal_length, petals, percent_angle_overlap = 0):
    """
    Draws a flower out of petals with no overlap by default.

    :param t: the turtle
    :param petal_length: length of the petals from center to tip
    :param petals: number of petals in the flower
    :param percent_angle_overlap: changes the thickness of the petals so they overlap (default 0 no overlap)
    """
    delta_angle = 360 / petals # the angle separating neighboring petals
    for _ in range(petals):
        draw_petal(t, petal_length, petals - petals * percent_angle_overlap / 100)
        t.left(delta_angle)

if __name__ == "__main__":
    # Create a turtle object
    t = turtle.Turtle()

    # Hide the turtle and set speed
    t.speed(10)  # 1 is slow, 10 is fast, 0 is instant
    # t.hideturtle()

    # Create a window to draw in
    # Create a new turtle screen and set its background color
    screen = turtle.Screen()
    screen.bgcolor("white")
    # Set the width and height of the screen
    screen.setup(width=600, height=600)
    # Clear the screen
    t.clear()

    """PUT YOUR DRAW CALLS TO FUNCTIONS HERE"""
    #draw_petal(t, 100, 6)
    draw_flower(t, 200, 9, 50)

    # Close the turtle graphics window when clicked
    turtle.exitonclick()