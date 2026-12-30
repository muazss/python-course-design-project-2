# Robot Drawing Project

**Authors:** Muaz, Heldanawit and Nen
**Project Type:** Python Course Design

## 1. Project Overview

This project uses Python's Turtle graphics library to draw a friendly robot. It demonstrates functions, modules, imports, coordinates and code reuse.

## 2. Requirements and Getting Started

**Requirements:**

- Python 3
- Tkinter
- Terminal or command prompt

No third-party packages are required.

**Run the project:**

```bash
python3 main.py
```

On Windows, use `python main.py`.

## 3. Features

- Robot body, arms, hands, legs and feet.
- Head, antenna and ears.
- Eyes, nose, cheeks and smiling mouth.
- Curved power cord.
- Modular and reusable drawing functions.

## 4. Usage

Run `python3 main.py` to open the Turtle graphics window and display the complete robot. Close the window to exit.

## 5. Code Structure

| File                  | Description                               |
| --------------------- | ----------------------------------------- |
| `main.py`             | Main program and robot assembly.          |
| `body_parts.py`       | Body, arms, hands, legs and feet.         |
| `head_parts.py`       | Head, antenna, ears, eyes and power cord. |
| `tests/test_robot.py` | Automated tests.                          |
| `test_cases.md`       | Test documentation.                       |
| `README.md`           | Project documentation.                    |

## 6. Drawing Model

The robot is created using drawing functions and coordinate positions. Rectangle and circle helpers are reused to create different components.

## 7. Test Plan

Run tests using:

```bash
python3 -m unittest discover -s tests
```

Three automated tests passed on December 30, 2026:

- Rectangle drawing.
- Ear drawing.
- Cheek positioning.

The complete graphical drawing still requires manual verification.

## 8. Course Milestones

| Stage        | Activity                                      |
| ------------ | --------------------------------------------- |
| Planning     | Design the robot and divide responsibilities. |
| Development  | Create drawing functions.                     |
| Integration  | Combine modules in `main.py`.                 |
| Testing      | Run automated tests and check the drawing.    |
| Presentation | Demonstrate and explain the project.          |

### Group Responsibilities

| Member     | Contribution                     |
| ---------- | -------------------------------- |
| Muaz       | `body_parts.py` and test record. |
| Heldanawit | `head_parts.py` and README.      |
| Nen        | `main.py` and demo video.        |

## 9. Submission Checklist

- [x] Python source files.
- [x] README documentation.
- [x] Automated tests.
- [x] Test record.
- [x] Three tests passed.
- [x] Verify complete graphical drawing.
- [x] Complete demo video and presentation.

## 10. Demo and Grading

**Suggested demonstration:**

1. Introduce the project.
2. Explain the Python files.
3. Run the robot drawing program.
4. Demonstrate the automated tests.
5. Explain each member's contribution.

Follow the instructor's requirements for grading and presentation.

## 11. Limitations and Future Improvements

**Limitations:**

- Only one predefined robot design.
- No interactive customization.
- Drawing is not automatically saved as an image.
- Automated tests cover only selected functions.

**Future Improvements:**

- Add customizable colours and designs.
- Add more automated tests.
- Allow saving the robot as an image.
- Improve robot features and appearance.
