# tracker_v1.py - the logic of version 1, moved into functions. Same bug.
def add(items, course, task, due):
    return items + [{"course": course, "task": task, "due": due}]


def open_items(items):
    return sorted(items, key=lambda item: item["due"])
