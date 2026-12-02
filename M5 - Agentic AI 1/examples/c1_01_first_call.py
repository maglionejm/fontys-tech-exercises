# Class 1, example 1: your first call to a language model.
import anthropic

client = anthropic.Anthropic()        # reads ANTHROPIC_API_KEY
MODEL = "claude-haiku-5-5"

reply = client.messages.create(
    model=MODEL,
    max_tokens=200,                   # upper limit for the answer
    messages=[{"role": "user",
               "content": "Explain what an AI agent is in one sentence."}],
)

for block in reply.content:           # the answer comes in blocks
    if block.type == "text":
        print(block.text)

print("tokens in :", reply.usage.input_tokens)
print("tokens out:", reply.usage.output_tokens)
print("stopped because:", reply.stop_reason)
