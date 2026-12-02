# Class 5, example 2: plan first, then act. The plan is data we can check.
import json
from agentkit import client, MODEL, text_of, run_agent
from studybuddy import TOOLS, FUNCTIONS

TASK = ("Which of my deadlines (AI and Marketing) comes first, "
        "and how many days away is it?")
PLAN = {"type": "object", "additionalProperties": False,
        "required": ["steps"], "properties": {
            "steps": {"type": "array", "items": {"type": "string"}}}}

reply = client.messages.create(
    model=MODEL, max_tokens=400,
    system="You plan work for an agent with these tools: get_today, "
           "get_deadlines(course), days_between(start, end). "
           "Write at most 5 short steps. Do not solve the task.",
    output_config={"format": {"type": "json_schema", "schema": PLAN}},
    messages=[{"role": "user", "content": TASK}])
steps = json.loads(text_of(reply))["steps"]
for number, step in enumerate(steps, 1):
    print(f"plan {number}. {step}")

print()
answer = run_agent(TASK + "\nFollow this plan:\n" + "\n".join(steps),
                   TOOLS, FUNCTIONS)
print("\nANSWER:", answer)
