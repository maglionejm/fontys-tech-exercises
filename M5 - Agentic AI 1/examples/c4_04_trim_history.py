# Class 4, example 4: when the history gets long, summarise the old part.
import anthropic

client = anthropic.Anthropic()
MODEL = "claude-haiku-5-5"

def ask(messages, max_tokens=150):
    reply = client.messages.create(model=MODEL, max_tokens=max_tokens,
                                   messages=messages)
    return "".join(b.text for b in reply.content if b.type == "text")

def compact(history, keep=2):
    old, recent = history[:-keep], history[-keep:]
    talk = "\n".join(f"{m['role']}: {m['content']}" for m in old)
    summary = ask([{"role": "user", "content":
                    "Summarise the key facts in 2 sentences:\n" + talk}])
    return [{"role": "user", "content": "Summary so far: " + summary},
            {"role": "assistant", "content": "Understood."}] + recent

history = []
for fact in ["I am Sam, I study Marketing.", "My exam is on 18 December.",
             "I can study 2 hours a day.", "I prefer mornings."]:
    history += [{"role": "user", "content": fact},
                {"role": "assistant", "content": "Noted."}]

short = compact(history)
print("messages before:", len(history), "| after:", len(short))
print(short[0]["content"])
short.append({"role": "user", "content": "When is my exam?"})
print("still knows:", ask(short))
