# agentkit.py - the agent loop we build in class 3. Reused in classes 4-6.
import anthropic

client = anthropic.Anthropic()
MODEL = "claude-haiku-5-5"
stats = {"calls": 0, "tokens_in": 0, "tokens_out": 0}

def text_of(reply):
    return "".join(b.text for b in reply.content if b.type == "text")

def run_agent(task, tools, functions, system="You are a helpful assistant.",
              max_steps=6, show=True, model=MODEL):
    messages = [{"role": "user", "content": task}]
    for step in range(1, max_steps + 1):
        reply = client.messages.create(model=model, max_tokens=1000,
            system=system, tools=tools, messages=messages)
        stats["calls"] += 1
        stats["tokens_in"] += reply.usage.input_tokens
        stats["tokens_out"] += reply.usage.output_tokens
        messages.append({"role": "assistant", "content": reply.content})
        if reply.stop_reason != "tool_use":
            return text_of(reply)                      # the model is done
        results = []
        for block in reply.content:
            if block.type == "tool_use":
                try:
                    out = str(functions[block.name](**block.input))
                except Exception as error:             # tell the model
                    out = f"Error: {error}"
                if show:
                    print(f"  step {step}: {block.name}({block.input})"
                          f" -> {out[:50]}")
                results.append({"type": "tool_result",
                                "tool_use_id": block.id, "content": out})
        messages.append({"role": "user", "content": results})
    return "Stopped: step limit reached."
