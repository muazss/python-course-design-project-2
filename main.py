"""Entry point: draws the robot."""

from turtle import (circle, color, colormode, done, goto, hideturtle, pendown,
                    pensize, penup, setheading, setup, speed)

from body_parts import body, foot, hands, round_dot
from head_parts import ears, eyes, head, tail


def nose(x, y):
    """Draw the nose."""
    color("black", "orange")
    round_dot(x, y, 8)


def cheek(x, y):
    """Draw both cheeks."""
    color((255, 150, 150), (255, 150, 150))
    round_dot(x, y, 10)
    round_dot(x + 120, y, 10)


def mouth(x, y):
    """Draw a smile."""
    color("black")
    penup()
    goto(x, y)
    setheading(-60)
    pendown()
    circle(35, 120)


def setting():
    """Prepare the window and pen."""
    setup(840, 500)
    colormode(255)
    pensize(4)
    speed(10)
    hideturtle()


def main():
    setting()
    body(-65, 30)
    head(-80, 30)
    ears(-100, 75)
    eyes(-35, 120)
    nose(0, 85)
    cheek(-60, 75)
    mouth(-30, 65)
    hands(-65, 0)
    foot(-45, -135)
    tail(65, -70)
    done()


if __name__ == "__main__":
    main()
