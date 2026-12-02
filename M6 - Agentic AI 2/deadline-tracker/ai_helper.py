# ai_helper.py - the one place where the app talks to a language model.
import json
from datetime import date
import anthropic
from dotenv import load_dotenv

load_dotenv()                            # reads ANTHROPIC_API_KEY from .env
MODEL = "claude-haiku-5-5"
DAY = {"type": "object", "additionalProperties": False,
       "required": ["day", "focus", "hours"],
       "properties": {"day": {"type": "string"},
                      "focus": {"type": "string"},
                      "hours": {"type": "number"}}}
PLAN = {"type": "object", "additionalProperties": False,
        "required": ["days"],
        "properties": {"days": {"type": "array", "items": DAY}}}


def plan_week(deadlines, hours_per_day, today=None):
    today = today or date.today()
    reply = anthropic.Anthropic().messages.create(
        model=MODEL, max_tokens=800,
        system="You plan a student's next 5 days. Soonest deadline "
               f"first. Never more than {hours_per_day} hours per day. "
               "Focus is one short phrase.",
        output_config={"format": {"type": "json_schema", "schema": PLAN}},
        messages=[{"role": "user", "content":
                   f"Today is {today:%A %Y-%m-%d}. My deadlines: "
                   f"{json.dumps(deadlines)}"}])
    text = "".join(b.text for b in reply.content if b.type == "text")
    return json.loads(text)["days"]
