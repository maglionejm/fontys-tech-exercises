# Class 4, example 2: long-term memory is a file plus two tools.
import json
from pathlib import Path
from agentkit import run_agent
from studybuddy import tool

NOTES = Path("notes.json")

def save_note(text):
    notes = json.loads(NOTES.read_text()) if NOTES.exists() else []
    NOTES.write_text(json.dumps(notes + [text]))
    return "Saved."

def read_notes():
    return NOTES.read_text() if NOTES.exists() else "No notes yet."

TOOLS = [tool("save_note", "Save a fact about the student for later.",
              text="The fact, one sentence"),
         tool("read_notes", "Read all saved facts about the student.")]
FUNCTIONS = {"save_note": save_note, "read_notes": read_notes}
SYSTEM = ("You are StudyBuddy. Save lasting facts about the student with "
          "save_note. Read your notes before answering personal questions.")

print("SESSION 1")      # two separate runs: nothing shared but the file
print(run_agent("I study best in the morning and I hate group work.",
                TOOLS, FUNCTIONS, system=SYSTEM))
print("\nSESSION 2")
print(run_agent("When should I plan my study blocks?",
                TOOLS, FUNCTIONS, system=SYSTEM))
