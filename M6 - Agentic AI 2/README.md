# M6 - Agentic AI 2

Building and shipping software by directing a coding agent, in six practical classes. Running example: a Deadline Tracker.

Each class is one deck in `slides/`, in four chapters with an agenda: the big picture (numbers, history, real cases, sometimes an embedded video), how it works (the concept, plus what Anthropic, OpenAI, Google, AWS and Microsoft publish on it), hands-on, and your turn. Every piece of code on a slide is a runnable file here, and the output boxes on the slides come from real runs stored in `captured/` (December 2026, model `claude-haiku-5-5`). Wording differs from run to run; the structure does not. Each example is followed by a 'What you just saw' slide that explains it in plain words: what happened step by step, an everyday comparison, why it matters, and the new terms.

| Class | Deck | Material in this folder |
|---|---|---|
| 1 Vibe coding | `M6-class-1-vibe-coding.pptx` | `examples/class1/` (prompts, version 1 with its hidden bug, git) |
| 2 Specs and context | `M6-class-2-specs-and-context.pptx` | `examples/class2/`, `deadline-tracker/` (SPEC.md, CLAUDE.md, tracker.py, cli.py) |
| 3 Tests and debugging | `M6-class-3-tests-and-debugging.pptx` | `examples/class3/`, `deadline-tracker/tests/` |
| 4 A web app with an AI feature | `M6-class-4-web-app-with-ai.pptx` | `deadline-tracker/app.py`, `ai_helper.py` |
| 5 Extending your coding agent | `M6-class-5-extending-your-agent.pptx` | `deadline-tracker/.claude/`, `mcp_server.py`, `.mcp.json` |
| 6 Ship it safely | `M6-class-6-ship-it-safely.pptx` | `examples/class6/`, `.github/workflows/tests.yml` |

## Labs that belong to class 5

Two guided labs run inside Claude Code on the small ready-made project in [`lab/`](lab/): its own `CLAUDE.md`, two skills, a subagent, hooks and a few documents to ask about. Every command in the guides is shown with the output it produced.

| Lab | Guide |
|---|---|
| Skills and MCP | [lab/02-lab-claude-code-skills-and-mcp.md](lab/02-lab-claude-code-skills-and-mcp.md) |
| Subagents, hooks and permissions | [lab/04-lab-claude-code-subagents-and-teams.md](lab/04-lab-claude-code-subagents-and-teams.md) |

The labs need Claude Code (`npm install -g @anthropic-ai/claude-code`, then `claude` inside the `lab/` folder) and cost a few cents per run.

## Running the code

```bash
cd deadline-tracker
pip install -r requirements.txt
pytest -q                           # 8 checks, no key needed
python cli.py add AI "Paper" 2026-12-18
cp .env.example .env                # paste your own key, then:
streamlit run app.py
```

Class 1 and class 5 use a coding agent; the decks use Claude Code, and the method (describe, run, read, refine) works with any of them.

Every example that calls a model costs a little money on your own key.

## Rebuilding the decks

The decks are generated: `.venv/bin/python scripts/decks/agentic/build_all.py` from the repository root. Slides read their code from the files in this folder, so editing a file and rebuilding updates the slide.
