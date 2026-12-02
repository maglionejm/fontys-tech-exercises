# M5 - Agentic AI 1

From a single model call to an agent, in six classes for beginners. Running example: StudyBuddy, a study assistant.

Each class is one deck in `slides/`, in four chapters with an agenda: the big picture (numbers, history, real cases, sometimes an embedded video), how it works (the concept, plus what Anthropic, OpenAI, Google, AWS and Microsoft publish on it), hands-on, and your turn. Every piece of code on a slide is a runnable file here, and the output boxes on the slides come from real runs stored in `captured/` (December 2026, model `claude-haiku-5-5`). Wording differs from run to run; the structure does not.

| Class | Deck | Code in `examples/` |
|---|---|---|
| 1 From chatbot to agent | `M5-class-1-from-chatbot-to-agent.pptx` | `c1_01` to `c1_04` |
| 2 Tools | `M5-class-2-tools.pptx` | `c2_01` to `c2_04` |
| 3 The agent loop | `M5-class-3-the-agent-loop.pptx` | `agentkit.py`, `studybuddy.py`, `c3_01` to `c3_04` |
| 4 Context, memory, knowledge | `M5-class-4-context-memory-knowledge.pptx` | `c4_01` to `c4_04` |
| 5 Plans, structure, guardrails | `M5-class-5-plans-structure-guardrails.pptx` | `c5_01` to `c5_04` |
| 6 Evals and teams of agents | `M5-class-6-evals-and-teams.pptx` | `c6_01` to `c6_04` |

## Running the code

```bash
pip install anthropic
export ANTHROPIC_API_KEY=...        # your own key; never put it in code
cd examples
python c3_01_loop.py
```

Run the examples from the `examples/` folder: from class 3 on they import `agentkit.py` and `studybuddy.py` from it.

Every example that calls a model costs a little money on your own key.

## Rebuilding the decks

The decks are generated: `.venv/bin/python scripts/decks/agentic/build_all.py` from the repository root. Slides read their code from the files in this folder, so editing a file and rebuilding updates the slide.
