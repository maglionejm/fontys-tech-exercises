# cli.py - the command line. It only talks to the user and calls tracker.py.
import argparse
import tracker

parser = argparse.ArgumentParser(description="Deadline Tracker")
commands = parser.add_subparsers(dest="command", required=True)
new = commands.add_parser("add", help="add a deadline")
new.add_argument("course")
new.add_argument("task")
new.add_argument("due", help="YYYY-MM-DD")
commands.add_parser("list", help="show open deadlines")
done = commands.add_parser("done", help="mark a deadline as done")
done.add_argument("task")
args = parser.parse_args()

items = tracker.load()
try:
    if args.command == "add":
        items = tracker.add(items, args.course, args.task, args.due)
        print(f"Added: {args.task}")
    elif args.command == "done":
        items = tracker.mark_done(items, args.task)
        print(f"Done: {args.task}")
    tracker.save(items)
except ValueError as problem:
    print("Not saved:", problem)

for item in tracker.open_items(items):
    print(f"{tracker.days_left(item):4} days  {item['due']}  "
          f"{item['course']:10} {item['task']}")
