# Class 5, example 1: structured output. An answer our code can read.
import json
import anthropic

client = anthropic.Anthropic()
MODEL = "claude-haiku-5-5"

SCHEMA = {
    "type": "object",
    "properties": {
        "course": {"type": "string"},
        "task": {"type": "string"},
        "due": {"type": "string", "description": "YYYY-MM-DD"},
        "urgent": {"type": "boolean"},
    },
    "required": ["course", "task", "due", "urgent"],
    "additionalProperties": False,
}
EMAIL = ("Hi all, reminder: the campaign plan for Marketing must be in "
         "by 11 December 2026. No extensions this time! - Prof. Jansen")

reply = client.messages.create(
    model=MODEL, max_tokens=300,
    output_config={"format": {"type": "json_schema", "schema": SCHEMA}},
    messages=[{"role": "user",
               "content": "Extract the deadline from this email:\n" + EMAIL}],
)
data = json.loads("".join(b.text for b in reply.content if b.type == "text"))
print(data)
print("due date as a field:", data["due"], "| urgent:", data["urgent"])
