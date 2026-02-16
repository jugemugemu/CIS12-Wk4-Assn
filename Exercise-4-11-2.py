import turtle

"""PUT YOUR FUNCTIONS HERE"""
def rhombus(t, side, angle):
    t.forward(side) # starts oriented to the right
    t.left(angle)
    t.forward(side)
    t.left(180 - angle)
    t.forward(side)
    t.left(angle)
    t.forward(side)
    t.left(180 - angle) # reset orientation to the right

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
    rhombus(t, 50, 60)

    # Close the turtle graphics window when clicked
    turtle.exitonclick()