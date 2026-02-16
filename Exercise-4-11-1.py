import turtle

"""PUT YOUR FUNCTIONS HERE"""
def rectangle(t, width, height):
    t.forward(width) # starts oriented to the right
    t.left(90) # turn up
    t.forward(height)
    t.left(90) # turn left
    t.forward(width)
    t.left(90) # turn down
    t.forward(height)
    t.left(90) # reset orientation to the right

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
    rectangle(t, 80, 40)

    # Close the turtle graphics window when clicked
    turtle.exitonclick()