We are adding "mark a deadline as done" (feature 3 in SPEC.md).

Step 1. Write the tests first in tests/test_tracker.py:
        - marking a task sets done to true
        - a done task no longer appears in open_items
        - an unknown task raises ValueError with a clear message
Step 2. Run pytest and show me that the new tests FAIL.
Step 3. Only then write mark_done in tracker.py.
Step 4. Run pytest again and show me that everything passes.

Do not touch any other function.
