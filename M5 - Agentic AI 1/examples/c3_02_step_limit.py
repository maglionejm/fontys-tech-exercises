# Class 3, example 2: a step limit keeps a confused agent from running on.
from agentkit import run_agent, stats
from studybuddy import TOOLS, FUNCTIONS

TASK = "How many days do I have left for my Marketing campaign plan?"

for limit in (1, 6):
    stats.update(calls=0, tokens_in=0, tokens_out=0)
    print(f"--- max_steps = {limit} ---")
    answer = run_agent(TASK, TOOLS, FUNCTIONS, max_steps=limit)
    print("ANSWER:", answer)
    print("model calls:", stats["calls"],
          "| tokens in:", stats["tokens_in"], "\n")
