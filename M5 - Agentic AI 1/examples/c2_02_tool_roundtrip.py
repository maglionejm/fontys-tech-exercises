# Class 2, example 2: run the tool ourselves and send the result back.
import anthropic

client = anthropic.Anthropic()
MODEL = "claude-haiku-5-5"

def get_deadlines(course):
    data = {"AI": "Paper on generative AI, due Friday 23:59"}
    return data.get(course, "No deadlines found.")

TOOL = {"name": "get_deadlines",
        "description": "Return the student's open deadlines for one course.",
        "input_schema": {"type": "object", "required": ["course"],
                         "properties": {"course": {"type": "string"}}}}

messages = [{"role": "user", "content": "What is due in my AI course?"}]
reply = client.messages.create(model=MODEL, max_tokens=300,
                               tools=[TOOL], messages=messages)
request = next(b for b in reply.content if b.type == "tool_use")
result = get_deadlines(**request.input)          # OUR code runs it

messages.append({"role": "assistant", "content": reply.content})
messages.append({"role": "user", "content": [
    {"type": "tool_result", "tool_use_id": request.id, "content": result}]})
final = client.messages.create(model=MODEL, max_tokens=300,
                               tools=[TOOL], messages=messages)
print("".join(b.text for b in final.content if b.type == "text"))
