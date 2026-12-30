"""Run from the project folder: python -m unittest discover tests"""

import os
import sys
import unittest
from unittest.mock import patch

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import body_parts
import head_parts
import main


class RobotTests(unittest.TestCase):
    def test_rectangle_has_four_sides(self):
        with patch.multiple(body_parts, penup=unittest.mock.DEFAULT,
                            goto=unittest.mock.DEFAULT,
                            setheading=unittest.mock.DEFAULT,
                            pendown=unittest.mock.DEFAULT,
                            begin_fill=unittest.mock.DEFAULT,
                            end_fill=unittest.mock.DEFAULT,
                            left=unittest.mock.DEFAULT,
                            forward=unittest.mock.DEFAULT) as fake:
            body_parts.rectangle(0, 0, 30, 20)
        sides = [c.args[0] for c in fake["forward"].call_args_list]
        self.assertEqual(sides, [30, 20, 30, 20])

    def test_ears_draws_two_rectangles(self):
        with patch.object(head_parts, "color"), \
                patch.object(head_parts, "rectangle") as fake:
            head_parts.ears(0, 0)
        self.assertEqual(fake.call_count, 2)

    def test_cheeks_are_120_apart(self):
        with patch.object(main, "color"), \
                patch.object(main, "round_dot") as fake:
            main.cheek(-60, 75)
        xs = [c.args[0] for c in fake.call_args_list]
        self.assertEqual(xs, [-60, 60])


if __name__ == "__main__":
    unittest.main()
