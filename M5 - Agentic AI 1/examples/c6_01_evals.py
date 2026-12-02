# Class 6, example 1: an eval. Fixed questions, known answers, a score.
from agentkit import run_agent
from studybuddy import TOOLS, FUNCTIONS

SYSTEM = "You are StudyBuddy. Use the tools; never guess. Be brief."
CASES = [   # (question, text that must appear in a correct answer)
    ("How many days until my Marketing campaign plan is due?", "4"),
    ("What is the name of my AI deadline?", "mini-project"),
    ("How many deadlines do I have in Marketing?", "2"),
    ("What is due in my Chemistry course?", "Chemistry"),   # trap
    ("Which weekday is it today?", "Monday"),
]

passed = 0
for question, expected in CASES:
    answer = run_agent(question, TOOLS, FUNCTIONS, system=SYSTEM,
                       show=False)
    ok = expected.lower() in answer.lower()
    passed += ok
    print("PASS" if ok else "FAIL", "|", question)
    if not ok:
        print("      got:", answer[:80])

print(f"\nscore: {passed}/{len(CASES)}")
