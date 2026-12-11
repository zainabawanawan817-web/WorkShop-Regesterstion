# University Workshop Registration

A small command-line starter for the Agile Software Development Methods Lab 2.
The purpose is to practise issues, branches, reviews and merges using a runnable
application connected to the Lab 1 workshop-registration scenario.

## Requirements

- Python 3.10 or later.
- No third-party Python packages. The dependency information is in requirements.txt.
- Git and a text editor for the collaboration exercises.

## Run

Open a terminal in this directory:

```bash
python app.py
```

If Windows does not recognize `python`, try `py app.py`.
On macOS or Linux, use `python3 app.py` if needed.

Enter a listed workshop number to register. Enter lowercase `q` to quit.

## Practice data and rule

- Workshop 1 starts with 29 of 30 registrations.
- Workshop 2 starts full at 30 of 30.
- Workshop 3 starts with 10 of 30 registrations.
- The program refuses registration when capacity is reached.
- Data changes last only for the current run. Restarting reloads the seed data.
  This is a classroom starter with no accounts, database or web interface.

## Suggested student tasks

Make each change on its own branch and link its pull request to a real issue.
Use another student as reviewer.

| Student | File | Small contribution |
| --- | --- | --- |
| A | catalog.py | Display the remaining seats for every workshop. |
| B | messages.py | Include the workshop title and registration count in the success message. |
| C | app.py | Accept uppercase Q as well as lowercase q to quit. |
| D | workshops.json | Add a fourth workshop with a unique ID and valid capacity/count values. |
| E, if present | README.md | Add a manual verification checklist with expected results for six cases. |

In a four-student team, A-D perform the first four tasks. All members still
review someone else's change. The README contribution is an option for a fifth
student; it does not require changing the main program.

## Basic manual check

Run the application, enter `1`, then `1`, then `2`, then `x`, then `q`.
The first registration succeeds; the next two registration attempts report a
full workshop; the invalid choice is handled; the program exits normally.

The detailed instructor and student instructions are in LAB_2_WALKTHROUGH.md
in the root of the downloaded pack, outside this starter folder.
# WorkShop is exit on q 

A user can exit workshop.
# WorkShop-Regesterstion
A user can register in workshop.
git
======
# user see the remaing seats
A user can see the remainig-seats.

