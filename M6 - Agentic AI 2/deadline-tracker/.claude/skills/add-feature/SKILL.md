---
name: add-feature
description: Use when the user asks to add or change a feature of the
  Deadline Tracker. Guides the change from spec to passing tests.
---

# Add a feature, the way this project does it

1. Read SPEC.md. If the feature is not in it, propose the new lines
   for "Features" and "Acceptance criteria" and wait for approval.
2. Write the tests first in tests/test_tracker.py, one per criterion.
3. Run `pytest -q` and confirm the new tests fail.
4. Implement in tracker.py. Touch cli.py or app.py only to call it.
5. Run `pytest -q` until everything passes.
6. Summarise in three lines: what changed, which files, how to try it.

Never: add a package without asking, change an existing test to make
it pass, or put logic in cli.py or app.py.
