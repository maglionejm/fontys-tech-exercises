# Class 2, example 3: several tools. The model chooses, a dict dispatches.
from datetime import date
import anthropic

client = anthropic.Anthropic()
MODEL = "claude-haiku-5-5"

def tool(name, description, **params):       # small helper for schemas
    props = {p: {"type": "string", "description": d}
             for p, d in params.items()}
    return {"name": name, "description": description, "input_schema": {
        "type": "object", "properties": props, "required": list(params)}}

TOOLS = [
    tool("get_today", "Return today's date (YYYY-MM-DD) and weekday."),
    tool("get_deadlines", "Return open deadlines for one course.",
         course="Course name, e.g. 'AI'"),
]
FUNCTIONS = {
    "get_today": lambda: date.today().strftime("%Y-%m-%d, %A"),
    "get_deadlines": lambda course: "Paper, due 2026-12-04",
}

for question in ["What day is it?", "What is due for AI?", "Say hello."]:
    reply = client.messages.create(
        model=MODEL, max_tokens=300, tools=TOOLS,
        messages=[{"role": "user", "content": question}])
    asked = [b.name for b in reply.content if b.type == "tool_use"]
    print(f"{question:22} -> {asked or 'no tool, answers directly'}")
