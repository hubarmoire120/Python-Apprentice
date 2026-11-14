"""
# 30_Turtle_Tricks.py

In this assignment, you will use Tina the Turtle to draw multiple shapes on the screen.

- Draw two circles, each filled with a different color.
- Position the circles in different locations on the screen (they should not overlap).
- Use the turtle commands: begin_fill(), end_fill(), fillcolor(), circle(), and goto() to complete the task.
- Try different colors and positions.

Refer to the previous program, Meet_Tina.py for examples of how to use these turtle commands.
"""

# These lines are needed in most turtle programs
import turtle                           # Tell Python we want to work with the turtle
turtle.setup(600, 600, 0, 0)            # Set the size of the window

tina = turtle.Turtle()                  # Create a turtle named tina
tina.color("red")
tina.speed(20)

tina.fillcolor()
tina.begin_fill()
for i in range (360):
    tina.forward(1)
    tina.left(1)
tina.end_fill()

tina.color("yellow")
tina.fillcolor()
tina.begin_fill()
for i in range (360):
    tina.forward(1)
    tina.right(1)
tina.end_fill()
turtle.exitonclick()                    # Close the window when we click on it

# Save your progress by checking in your code.