# python-course-design-project-2
# Robot Drawing Project

**Authors:** Muaz, Heldanawit and Nen  
**Project type:** Python Course Design

## 1. Project overview

This project is a Python program that draws a friendly robot using Python's built-in `turtle` graphics library. The robot is assembled from separate parts, including its body, head, ears, eyes, nose, cheeks, mouth, arms, legs, feet and power cord.

The project demonstrates how to organize a Python program into modules and reusable functions. It uses function definitions, imports, loops, coordinates, drawing commands and automated unit tests. The program draws the robot in a graphics window; it does not store user records or other persistent data.

## 2. Requirements and getting started

### Requirements

- Python 3
- Tkinter support for the Turtle graphics window
- A terminal or command prompt
- No additional third-party Python packages are required

### Getting started

Download or clone the project and open a terminal in the project folder. Run:

```bash
python3 main.py
```

On Windows, use `python main.py` if `python3` is unavailable. A working desktop environment with Tkinter is required to display the Turtle window.

## 3. Features

| Feature | Result |
| --- | --- |
| Robot body | Draws the robot's blue body and yellow detail. |
| Head and antenna | Draws the head, antenna stem and red antenna tip. |
| Ears | Draws two ears on the sides of the head. |
| Eyes | Draws two eyes with white and black circles. |
| Face details | Draws the orange nose, two cheeks and a smiling mouth. |
| Arms and hands | Draws both arms and rounded hands. |
| Legs and feet | Draws two legs and feet. |
| Power cord | Draws a curved cord behind the robot. |

## 4. Usage

Open a terminal in the project folder and start the program:

```bash
python3 main.py
```

The Turtle graphics window opens and the program draws the complete robot automatically. There is no interactive menu; close the graphics window to finish the session.

### Example run

```text
$ python3 main.py
```

Expected result: a Turtle graphics window opens and displays the robot. The program waits at the Turtle `done()` command until the drawing window is closed.

## 5. Code structure

The project is divided into modules so that different drawing responsibilities are kept separate.

| File | Responsibility |
| --- | --- |
| `main.py` | Entry point; configures the Turtle window and draws the complete robot by calling the component functions. It also defines the nose, cheeks and mouth. |
| `body_parts.py` | Provides rectangle and circle helpers, and draws the body, arms, hands, legs and feet. |
| `head_parts.py` | Draws the head, antenna, ears, eyes and power cord. |
| `tests/test_robot.py` | Contains automated unit tests for selected drawing functions. |
| `test_cases.md` | Records the test cases and their current status. |
| `README.md` | Explains the project, setup, usage, structure and testing. |

### How the modules work together

`main.py` imports `body()` and other body drawing functions from `body_parts.py`. It imports `head()`, `ears()`, `eyes()` and `tail()` from `head_parts.py`. The `head_parts.py` module also reuses the `rectangle()` and `round_dot()` helpers from `body_parts.py`.

## 6. Drawing model

The project does not use a database or a record-based data model. It represents the robot visually through drawing functions and coordinate positions.

- Drawing functions receive x- and y-coordinate arguments.
- `rectangle(x, y, width, height)` draws a filled rectangle, using `(x, y)` as its bottom-left corner.
- `round_dot(x, y, radius)` draws a filled circle centred at `(x, y)`.
- Component functions combine these helpers to create the robot's body and features.
- `main()` calls the component functions in sequence to assemble the complete drawing.

## 7. Test plan

Run the automated tests from the project folder:

```bash
python3 -m unittest discover -s tests
```

The current automated test file contains three tests:

| Test | What it checks | Result |
| --- | --- | --- |
| Rectangle sides | `rectangle(0, 0, 30, 20)` draws sides of 30, 20, 30 and 20 units. | Passed |
| Ears | `ears(0, 0)` calls the rectangle function twice. | Passed |
| Cheeks | `cheek(-60, 75)` draws circles at x-coordinates -60 and 60. | Passed |

The three automated tests passed when run with `python3 -m unittest discover -s tests` on December 30, 2026. The full graphical drawing should also be checked manually by running `python3 main.py`; the test record currently marks this visual check as not yet checked.

See `test_cases.md` for the test record.

## 8. Course milestones

The project files identify three group members and their initial areas of responsibility. No dated course milestone schedule is recorded in the project files.

### Group responsibilities

| Member | Recorded responsibility |
| --- | --- |
| Muaz | `body_parts.py` and test record |
| Heldanawit | `head_parts.py` and README |
| Nen | `main.py` and demo video |

### Project workflow

| Milestone | Project activity |
| --- | --- |
| Planning | Decide the robot's components and divide the work among group members. |
| Development | Implement the drawing functions in the separate Python modules. |
| Integration | Import the component functions into `main.py` and assemble the robot. |
| Testing | Run the automated tests and check the complete drawing in the Turtle window. |
| Presentation | Demonstrate the program and explain the modules and each member's contribution. |

These are project workflow stages, not a record of specific dates or completed course sessions.

## 9. Submission checklist

- [x] Python source files included (`main.py`, `body_parts.py` and `head_parts.py`)
- [x] README with setup instructions and project description
- [x] Automated test file included
- [x] Test record included in `test_cases.md`
- [x] Three automated tests pass
- [ ] Run and verify the complete Turtle drawing on the submission computer
- [ ] Confirm any additional course submission requirements
- [ ] Ensure the demo video is complete
- [ ] Prepare the project presentation and explanation

## 10. Demo and grading

### Suggested demonstration

1. Introduce the project and explain that it draws a robot using Python Turtle.
2. Show the project folder and explain the purpose of `main.py`, `body_parts.py` and `head_parts.py`.
3. Run `python3 main.py` and show the robot being drawn.
4. Explain how the rectangle and circle helper functions are reused to draw different parts.
5. Show the automated tests by running `python3 -m unittest discover -s tests`.
6. Explain each group member's recorded contribution.

The project files do not specify grading weights or an official presentation duration. Follow the instructor's requirements for those details.

## 11. Limitations and next steps

### Current limitations

- The program draws one predefined robot; users cannot customize it through a menu or graphical controls.
- The drawing is displayed in a Turtle graphics window and is not saved automatically as an image.
- Automated tests cover selected drawing operations, but do not verify every robot component or the final visual appearance.
- The full graphical run is still marked as not yet checked in `test_cases.md`.

### Possible improvements

- Add options to customize robot colours, dimensions and features.
- Allow users to choose different robot designs.
- Add tests for more drawing functions and component positions.
- Add an option to save the finished drawing as an image.
- Improve the visual layout and add more details to the robot.
