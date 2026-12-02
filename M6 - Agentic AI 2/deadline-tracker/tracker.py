# tracker.py - the logic of Deadline Tracker. No printing, easy to test.
import json
from datetime import date
from pathlib import Path

FILE = Path("deadlines.json")


def load(path=FILE):
    return json.loads(path.read_text()) if path.exists() else []


def save(items, path=FILE):
    path.write_text(json.dumps(items, indent=2))


def add(items, course, task, due):
    date.fromisoformat(due)              # ValueError if not YYYY-MM-DD
    if not course.strip() or not task.strip():
        raise ValueError("Course and task cannot be empty.")
    new = {"course": course.strip(), "task": task.strip(),
           "due": due, "done": False}
    return items + [new]


def days_left(item, today=None):
    today = today or date.today()
    return (date.fromisoformat(item["due"]) - today).days


def open_items(items):
    todo = [item for item in items if not item["done"]]
    return sorted(todo, key=lambda item: item["due"])


def mark_done(items, task):
    if task not in [item["task"] for item in items]:
        raise ValueError(f"No deadline called '{task}'.")
    return [{**item, "done": item["done"] or item["task"] == task}
            for item in items]
