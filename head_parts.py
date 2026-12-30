"""Head, ears, eyes and power cord."""

from turtle import (circle, color, goto, pendown, penup, setheading, xcor,
                    ycor)

from body_parts import rectangle, round_dot


def head(x, y):
    """Draw the head and antenna."""
    color("black", (120, 200, 210))
    rectangle(x, y, 160, 140)
    rectangle(x + 76, y + 140, 8, 30)
    color("black", "red")
    round_dot(x + 80, y + 180, 12)


def ears(x, y):
    """Draw both ears."""
    color("black", "gray")
    rectangle(x, y, 20, 45)
    rectangle(x + 180, y, 20, 45)


def eyes(x, y):
    """Draw both eyes."""
    for eye_x in (x, x + 70):
        color("black", "white")
        round_dot(eye_x, y, 22)
        color("black", "black")
        round_dot(eye_x, y, 8)


def tail(x, y):
    """Draw the power cord."""
    color("black")
    penup()
    goto(x, y)
    setheading(-20)
    pendown()
    circle(60, 80)
    circle(-30, 90)
    color("black", "black")
    round_dot(xcor(), ycor(), 6)
