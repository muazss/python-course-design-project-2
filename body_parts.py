"""Shape helpers, body, hands and feet."""

from turtle import (begin_fill, circle, color, end_fill, forward, goto, left,
                    pendown, pensize, penup, setheading)


def rectangle(x, y, width, height):
    """Draw a filled rectangle; (x, y) is the bottom-left corner."""
    penup()
    goto(x, y)
    setheading(0)
    pendown()
    begin_fill()
    for side in (width, height, width, height):
        forward(side)
        left(90)
    end_fill()


def round_dot(x, y, radius):
    """Draw a filled circle centred on (x, y)."""
    penup()
    goto(x, y - radius)
    setheading(0)
    pendown()
    begin_fill()
    circle(radius)
    end_fill()


def body(x, y):
    """Draw the body; (x, y) is the top-left corner."""
    color("black", (90, 150, 220))
    rectangle(x, y - 140, 130, 140)
    color("black", "yellow")
    round_dot(x + 65, y - 60, 20)


def hands(x, y):
    """Draw both arms and hands."""
    for start_x, end_x in ((x, x - 50), (x + 130, x + 180)):
        color("gray", "gray")
        pensize(10)
        penup()
        goto(start_x, y)
        pendown()
        goto(end_x, y - 50)
        pensize(4)
        color("black", (120, 200, 210))
        round_dot(end_x, y - 50, 15)


def foot(x, y):
    """Draw both legs and feet."""
    for leg_x in (x, x + 65):
        color("black", "gray")
        rectangle(leg_x, y, 25, 25)
        color("black", "black")
        rectangle(leg_x - 10, y - 25, 45, 25)
