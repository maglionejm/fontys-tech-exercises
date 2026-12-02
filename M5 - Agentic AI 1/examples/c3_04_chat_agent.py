# Class 3, example 4: an agent you can chat with in the terminal.
from agentkit import run_agent
from studybuddy import TOOLS, FUNCTIONS

SYSTEM = ("You are StudyBuddy, a study assistant. Use the tools for dates "
          "and deadlines. Answer in one or two sentences.")

print("StudyBuddy is ready. Type 'quit' to stop.")
while True:
    question = input("you > ").strip()
    if question.lower() in ("quit", "exit", ""):
        break
    print("bot >", run_agent(question, TOOLS, FUNCTIONS, system=SYSTEM))
