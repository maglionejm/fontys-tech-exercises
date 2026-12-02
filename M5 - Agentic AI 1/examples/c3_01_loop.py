# Class 3, example 1: one question, several steps. The loop does the work.
from agentkit import run_agent
from studybuddy import TOOLS, FUNCTIONS

answer = run_agent(
    "How many days do I have left for my Marketing campaign plan?",
    TOOLS, FUNCTIONS,
    system="You are StudyBuddy, a study assistant. Use the tools; "
           "never guess dates. Answer in one or two sentences.",
)
print("\nANSWER:", answer)
