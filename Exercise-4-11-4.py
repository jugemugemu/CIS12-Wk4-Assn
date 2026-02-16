import turtle
from math import cos, sqrt, pi, radians

"""PUT YOUR FUNCTIONS HERE"""
def draw_triangle_iso(t, leg, apex_angle):
    apex_angle_rads = radians(apex_angle) # convert apex_angle from degrees to radians
    apex_angle_compliment = 180 - apex_angle
    base_angle = 90 - apex_angle / 2
    base_angle_compliment = 180 - base_angle
    base = sqrt(2 * leg**2 - 2 * leg**2 * cos(apex_angle_rads)) # determine base length using law of cosines

    t.right(apex_angle / 2)
    t.forward(leg)
    t.left(base_angle_compliment)
    t.forward(base)
    t.left(base_angle_compliment)
    t.forward(leg)
    t.left(apex_angle_compliment + apex_angle / 2) # resets the orientation to face right

def draw_pie(t, leg, sides):
    apex_angle = 360 / sides
    for _ in range(sides):
        draw_triangle_iso(t, leg, apex_angle)
        t.left(apex_angle) # rotate turtle to prepare for next triangle

if __name__ == "__main__":
    # Create a turtle object
    t = turtle.Turtle()

    # Hide the turtle and set speed
    t.speed(20)  # 1 is slow, 10 is fast, 0 is instant
    t.hideturtle()

    # Create a window to draw in
    # Create a new turtle screen and set its background color
    screen = turtle.Screen()
    screen.bgcolor("white")
    # Set the width and height of the screen
    screen.setup(width=600, height=600)
    # Clear the screen
    t.clear()

    """PUT YOUR DRAW CALLS TO FUNCTIONS HERE"""
    draw_pie(t, 60, 6)

    # Close the turtle graphics window when clicked
    turtle.exitonclick()