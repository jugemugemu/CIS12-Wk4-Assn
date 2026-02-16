import turtle

"""PUT YOUR FUNCTIONS HERE"""
def parallelogram(t, base, leg, angle):
    t.forward(base) # starts oriented to the right
    t.left(angle)
    t.forward(leg)
    t.left(180 - angle)
    t.forward(base)
    t.left(angle)
    t.forward(leg)
    t.left(180 - angle) # reset orientation to the right

def rectangle(t, width, height):
    parallelogram(t, width, height, 90)

def rhombus(t, side, angle):
    parallelogram(t, side, side, angle)

if __name__ == "__main__":
    # Create a turtle object
    t = turtle.Turtle()

    # Hide the turtle and set speed
    t.speed(10)  # 1 is slow, 10 is fast, 0 is instant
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
    rectangle(t, 70, 50)
    rhombus(t, 70, 30)

    # Close the turtle graphics window when clicked
    turtle.exitonclick()