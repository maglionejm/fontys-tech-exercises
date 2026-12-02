# Class 4, example 1: the context window fills up. Count before you send.
import anthropic

client = anthropic.Anthropic()
MODEL = "claude-haiku-5-5"

history = []
for turn in range(1, 5):
    history.append({"role": "user", "content":
                    f"Tell me study tip number {turn} in two sentences."})
    reply = client.messages.create(model=MODEL, max_tokens=120,
                                   messages=history)
    text = "".join(b.text for b in reply.content if b.type == "text")
    history.append({"role": "assistant", "content": text})
    print(f"turn {turn}: sent {reply.usage.input_tokens:4} tokens, "
          f"got {reply.usage.output_tokens:3} back")

history.append({"role": "user", "content": "Summarise all tips."})
count = client.messages.count_tokens(model=MODEL, messages=history)
print("next call would send:", count.input_tokens, "tokens")
