# Class 2, example 4: a calculator tool. Typed inputs, exact results.
import anthropic

client = anthropic.Anthropic()
MODEL = "claude-haiku-5-5"

def multiply(a, b):
    return a * b

TOOL = {"name": "multiply",
        "description": "Multiply two numbers exactly. Use for any product.",
        "input_schema": {"type": "object", "required": ["a", "b"],
                         "properties": {"a": {"type": "number"},
                                        "b": {"type": "number"}}}}

messages = [{"role": "user", "content": "What is 48,217 x 3,906?"}]
reply = client.messages.create(model=MODEL, max_tokens=300,
                               tools=[TOOL], messages=messages)
request = next(b for b in reply.content if b.type == "tool_use")
print("model asked for:", request.name, request.input)

messages += [{"role": "assistant", "content": reply.content},
             {"role": "user", "content": [{
                 "type": "tool_result", "tool_use_id": request.id,
                 "content": str(multiply(**request.input))}]}]
final = client.messages.create(model=MODEL, max_tokens=300,
                               tools=[TOOL], messages=messages)
print("".join(b.text for b in final.content if b.type == "text"))
