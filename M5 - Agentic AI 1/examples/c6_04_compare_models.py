# Class 6, example 4: same eval, two models. Quality, tokens and time.
import time
from agentkit import run_agent, stats
from studybuddy import TOOLS, FUNCTIONS

CASES = [
    ("How many days until my Marketing campaign plan is due?", "4"),
    ("How many deadlines do I have in Marketing?", "2"),
    ("Which weekday is it today?", "Monday"),
]

for model in ("claude-haiku-5-5", "claude-sonnet-5-5"):
    stats.update(calls=0, tokens_in=0, tokens_out=0)
    start, passed = time.time(), 0
    for question, expected in CASES:
        answer = run_agent(question, TOOLS, FUNCTIONS, show=False,
                           model=model,
                           system="Use the tools; never guess. Be brief.")
        passed += expected.lower() in answer.lower()
    print(f"{model:18} score {passed}/{len(CASES)} | "
          f"calls {stats['calls']:2} | tokens in {stats['tokens_in']:5} "
          f"out {stats['tokens_out']:4} | {time.time() - start:4.1f}s")
