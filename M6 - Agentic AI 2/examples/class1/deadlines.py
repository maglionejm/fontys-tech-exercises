# deadlines.py - version 1, written by the coding agent from one prompt.
import json
import sys
from pathlib import Path

FILE = Path("deadlines.json")


def load():
    return json.loads(FILE.read_text()) if FILE.exists() else []


def main():
    items = load()
    command = sys.argv[1] if len(sys.argv) > 1 else "list"
    if command == "add":
        course, task, due = sys.argv[2:5]
        items.append({"course": course, "task": task, "due": due})
        FILE.write_text(json.dumps(items, indent=2))
        print(f"Added: {task} ({course}), due {due}")
    elif command == "list":
        for item in sorted(items, key=lambda i: i["due"]):
            print(f"{item['due']}  {item['course']:10} {item['task']}")
    else:
        print("Usage: python deadlines.py add COURSE TASK DUE | list")


if __name__ == "__main__":
    main()
