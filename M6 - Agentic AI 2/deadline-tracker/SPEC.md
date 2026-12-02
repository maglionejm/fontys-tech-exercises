# Deadline Tracker - spec

## Goal
A student sees at a glance what is due next and how many days are left.

## User
One student, on their own laptop. No accounts, no internet.

## Features
1. Add a deadline: course, task, due date.
2. List open deadlines, soonest first, with days left.
3. Mark a deadline as done.

## Acceptance criteria
- Dates are typed and stored as YYYY-MM-DD. Anything else is refused
  with a clear message.
- A deadline due on 2027-01-02 is listed AFTER one due on 2026-12-18.
- An overdue deadline shows a negative number of days.
- Empty course or task is refused.
- Data survives closing the program (deadlines.json).

## Out of scope (do not build)
- Reminders, calendars, multiple users, a web page.

## Technical constraints
- Python 3.11+, standard library only.
- Logic in tracker.py (no printing), commands in cli.py.
