# Class 2, example 1: describe a tool, and watch the model ask for it.
import anthropic

client = anthropic.Anthropic()
MODEL = "claude-haiku-5-5"

deadline_tool = {
    "name": "get_deadlines",
    "description": "Return the student's open deadlines for one course.",
    "input_schema": {
        "type": "object",
        "properties": {"course": {"type": "string",
                                  "description": "Course name, e.g. 'AI'"}},
        "required": ["course"],
    },
}

reply = client.messages.create(
    model=MODEL, max_tokens=300, tools=[deadline_tool],
    messages=[{"role": "user", "content": "What is due in my AI course?"}],
)

print("stopped because:", reply.stop_reason)
for block in reply.content:
    if block.type == "tool_use":
        print("tool :", block.name)
        print("input:", block.input)
