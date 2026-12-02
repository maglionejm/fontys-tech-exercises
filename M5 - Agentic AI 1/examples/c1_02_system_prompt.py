# Class 1, example 2: the system prompt gives the model its role.
import anthropic

client = anthropic.Anthropic()
MODEL = "claude-haiku-5-5"
QUESTION = "I have three deadlines this week. What should I do?"

ROLES = {
    "strict coach": "You are a strict study coach. Answer in 2 short "
                    "sentences. Be direct.",
    "kind friend": "You are a kind friend. Answer in 2 short sentences. "
                   "Be warm and encouraging.",
}

for name, system in ROLES.items():
    reply = client.messages.create(
        model=MODEL, max_tokens=150, system=system,
        messages=[{"role": "user", "content": QUESTION}],
    )
    text = "".join(b.text for b in reply.content if b.type == "text")
    print(f"--- {name} ---\n{text}\n")
