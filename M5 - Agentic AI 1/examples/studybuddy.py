# studybuddy.py - the tools of our running example: a study assistant.
from datetime import date

DEADLINES = {
    "AI": [("Agent mini-project", "2026-12-18")],
    "Marketing": [("Campaign plan", "2026-12-11"),
                  ("Peer review", "2026-12-15")],
}

def get_today():
    return date(2026, 12, 7).strftime("%Y-%m-%d, %A")   # fixed for class

def get_deadlines(course):
    if course not in DEADLINES:
        raise ValueError(f"Unknown course. Known: {list(DEADLINES)}")
    return "; ".join(f"{name}, due {day}" for name, day in DEADLINES[course])

def days_between(start, end):
    return (date.fromisoformat(end) - date.fromisoformat(start)).days

def tool(name, description, **params):
    props = {p: {"type": "string", "description": d}
             for p, d in params.items()}
    return {"name": name, "description": description, "input_schema": {
        "type": "object", "properties": props, "required": list(params)}}

TOOLS = [
    tool("get_today", "Return today's date (YYYY-MM-DD) and weekday."),
    tool("get_deadlines", "Return open deadlines for one course.",
         course="Course name, e.g. 'AI' or 'Marketing'"),
    tool("days_between", "Number of days from start to end.",
         start="YYYY-MM-DD", end="YYYY-MM-DD"),
]
FUNCTIONS = {"get_today": get_today, "get_deadlines": get_deadlines,
             "days_between": days_between}
