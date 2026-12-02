# Class 1, example 4: what a model alone cannot do.
import anthropic

client = anthropic.Anthropic()
MODEL = "claude-haiku-5-5"

QUESTIONS = [
    "What is today's date? Answer in one short sentence.",
    "When is my next deadline for the AI course? One short sentence.",
    "Email my professor that I will be late. One short sentence.",
]

for question in QUESTIONS:
    reply = client.messages.create(
        model=MODEL, max_tokens=400,
        messages=[{"role": "user", "content": question}],
    )
    text = "".join(b.text for b in reply.content if b.type == "text")
    print("Q:", question)
    print("A:", text.strip(), "\n")
