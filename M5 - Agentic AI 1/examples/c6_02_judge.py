# Class 6, example 2: a model as judge, for answers a keyword cannot grade.
import json
from agentkit import client, MODEL, text_of

VERDICT = {"type": "object", "additionalProperties": False,
           "required": ["passed", "reason"],
           "properties": {"passed": {"type": "boolean"},
                          "reason": {"type": "string"}}}
RUBRIC = ("Pass only if the answer (1) gives a concrete plan with days, "
          "(2) respects the 2 hours per day limit, (3) is under 80 words.")

def judge(question, answer):
    reply = client.messages.create(
        model=MODEL, max_tokens=300,
        system="You grade answers strictly against a rubric.",
        output_config={"format": {"type": "json_schema", "schema": VERDICT}},
        messages=[{"role": "user", "content":
                   f"Rubric: {RUBRIC}\nQuestion: {question}\n"
                   f"Answer: {answer}"}])
    return json.loads(text_of(reply))

QUESTION = "Plan my 3 days before the exam. I can study 2 hours a day."
ANSWERS = [
    "Mon: 2h chapters 1-2. Tue: 2h chapters 3-4. Wed: 2h practice exam.",
    "Just study as much as you can, maybe 6 hours a day. Good luck!",
]
for answer in ANSWERS:
    verdict = judge(QUESTION, answer)
    print("PASS" if verdict["passed"] else "FAIL", "-", verdict["reason"])
