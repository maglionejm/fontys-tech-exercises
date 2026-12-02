# Class 1, example 3: the model remembers nothing. We send the history.
import anthropic

client = anthropic.Anthropic()
MODEL = "claude-haiku-5-5"

def ask(messages):
    reply = client.messages.create(model=MODEL, max_tokens=100,
                                   messages=messages)
    return "".join(b.text for b in reply.content if b.type == "text")

# Two separate calls: the second one has no idea who Sam is.
ask([{"role": "user", "content": "My name is Sam."}])
print("no history  :", ask([{"role": "user",
                             "content": "What is my name?"}]))

# One conversation: we keep a list and send all of it every time.
history = [{"role": "user", "content": "My name is Sam."}]
history.append({"role": "assistant", "content": ask(history)})
history.append({"role": "user", "content": "What is my name?"})
print("with history:", ask(history))
