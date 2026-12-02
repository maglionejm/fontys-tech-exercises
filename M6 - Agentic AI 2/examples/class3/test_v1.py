# test_v1.py - one test that states what "soonest first" means.
from tracker_v1 import add, open_items


def test_january_comes_after_december():
    items = []
    items = add(items, "Marketing", "Exam resit", "02-01-2027")
    items = add(items, "AI", "Agent mini-project", "18-12-2026")

    first = open_items(items)[0]

    assert first["task"] == "Agent mini-project"
