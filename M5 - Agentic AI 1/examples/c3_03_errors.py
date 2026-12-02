# Class 3, example 3: a tool fails. The error goes back to the model.
from agentkit import run_agent
from studybuddy import TOOLS, FUNCTIONS

# The student says "Artificial Intelligence"; the tool only knows "AI".
# get_deadlines raises ValueError, the loop turns it into text, and the
# model reads "Unknown course. Known: [...]" and tries again.
answer = run_agent(
    "What is due in my Artificial Intelligence course?",
    TOOLS, FUNCTIONS,
    system="You are StudyBuddy. If a tool returns an error, read it and "
           "fix your request. Answer briefly.",
)
print("\nANSWER:", answer)
