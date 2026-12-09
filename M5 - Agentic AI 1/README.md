# M5 - Agentic AI 1

From a single model call to an agent, in six classes for beginners. Running example: StudyBuddy, a study assistant.

Each class is one deck in `slides/`, in four chapters with an agenda: the big picture (numbers, history, real cases, sometimes an embedded video), how it works (the concept, plus what Anthropic, OpenAI, Google, AWS and Microsoft publish on it), hands-on, and your turn. Every piece of code on a slide is a runnable file here, and the output boxes on the slides come from real runs stored in `captured/` (December 2026, model `claude-haiku-5-5`). Wording differs from run to run; the structure does not. Each example is followed by a 'What you just saw' slide that explains it in plain words: what happened step by step, an everyday comparison, why it matters, and the new terms.

| Class | Deck | Code in `examples/` |
|---|---|---|
| 1 From chatbot to agent | `M5-class-1-from-chatbot-to-agent.pptx` | `c1_01` to `c1_04` |
| 2 Tools | `M5-class-2-tools.pptx` | `c2_01` to `c2_04` |
| 3 The agent loop | `M5-class-3-the-agent-loop.pptx` | `agentkit.py`, `studybuddy.py`, `c3_01` to `c3_04` |
| 4 Context, memory, knowledge | `M5-class-4-context-memory-knowledge.pptx` | `c4_01` to `c4_04` |
| 5 Plans, structure, guardrails | `M5-class-5-plans-structure-guardrails.pptx` | `c5_01` to `c5_04` |
| 6 Evals and teams of agents | `M5-class-6-evals-and-teams.pptx` | `c6_01` to `c6_04` |

## Final project: build your own agent

The module closes with an individual project in [`final-project/`](final-project/): each student designs a small agent for a job of their own choice, gives it at least three tools, keeps a human in charge of its risky action, tests it with an eval, improves it once and reports what they found. The [starter notebook](final-project/agent-final-project.ipynb) ships the agent loop, the approval gate, the eval function and a complete worked example; the [brief](final-project/README.md) has the requirements, the 100-point rubric and the hand-in rules, and [`guidelines.pdf`](final-project/guidelines.pdf) is the same on one page.

## Running the code

```bash
pip install anthropic
export ANTHROPIC_API_KEY=...        # your own key; never put it in code
cd examples
python c3_01_loop.py
```

Run the examples from the `examples/` folder: from class 3 on they import `agentkit.py` and `studybuddy.py` from it.

Every example that calls a model costs a little money on your own key.

## The four notebooks (classes 3 to 6)

From class 3 on, each class includes one notebook that shows the same idea at full depth on real models: notebook 01 with class 3, 02 with class 4, 03 with class 5, 04 with class 6. They use the `harness/` package in this folder, the full-size version of `examples/agentkit.py`. The agents in them work on **this repository**: their tools read the course's own files, so every answer can be checked by opening the file it cites.

**Notebook 1: From prompts to harnesses** (`01-from-prompts-to-harnesses.ipynb`)
- Shows where simple prompting stops: a question whose answer is not in the model's memory.
- Answers the same question three ways on the raw SDK: a bare prompt (no tools, no system prompt), a careful prompt (a system prompt for better behaviour), and a harness (a forty-line loop with two file-reading tools).
- Compares the results and the cost of the three approaches, then shows the loop the SDK ships.

**Notebook 2: Models, context, tools and skills** (`02-models-context-tools-and-skills.ipynb`)
- Reads model facts and prices from the API and compares three Claude models on one question.
- Treats the context window as a budget: real token counts, a growing session, compaction written by the model, notes outside the window.
- Shows how to design tool schemas and error messages an agent can act on, and measures the SKILL.md standard on the real tokenizer.
- Lab 2 runs skills and an MCP server inside Claude Code.

**Notebook 3: Building a harness** (`03-building-a-harness.ipynb`)
- Builds the harness step by step with the `harness/` package: the loop and its stop conditions, hooks and permissions on real behaviour, the five workflow patterns.
- Integrates tools, handles their errors gracefully, and measures the result with an eval suite over three harness configurations, trap cases included.
- Reads traces, counts tokens and turns them into a bill; runs the evals in CI.

**Notebook 4: Sub-agents, teams and the discipline** (`04-sub-agents-teams-and-the-discipline.ipynb`)
- Covers the advanced shapes: a lead that delegates to fresh workers, orchestrator versus lead, a team on a shared task board, handoffs.
- Measures the failure modes on real usage: runaway prevention, context pollution, cost multiplication.
- Introduces harness engineering as a design discipline: instruction files, executable guards, evals in CI, observability, permission design.
- Lab 4 runs subagents, hooks, permission modes and agent teams inside Claude Code.

| # | Notebook | Lab |
|---|----------|-----|
| 01 | [From prompts to harnesses](01-from-prompts-to-harnesses.ipynb) | - |
| 02 | [Models, context, tools and skills](02-models-context-tools-and-skills.ipynb) | [Skills and MCP in Claude Code](../M6%20-%20Agentic%20AI%202/lab/02-lab-claude-code-skills-and-mcp.md) |
| 03 | [Building a harness](03-building-a-harness.ipynb) | - |
| 04 | [Sub-agents, teams and the discipline](04-sub-agents-teams-and-the-discipline.ipynb) | [Subagents, teams, hooks and permissions in Claude Code](../M6%20-%20Agentic%20AI%202/lab/04-lab-claude-code-subagents-and-teams.md) |

The slides for these notebooks are part of the class decks in [`slides/`](slides/); the labs belong to [M6 - Agentic AI 2](../M6%20-%20Agentic%20AI%202/README.md), class 5.

## Key concepts across the notebooks

- The distinction between the model and the harness in agent design: the model is the engine, the harness is the rest of the car.
- The surrounding machinery moves the result as much as the choice of model does; the notebooks measure that rather than assert it.
- Security when an agent touches files or external systems: path guards, risk levels, permission rules and hooks that run outside the model.
- Cost awareness: every experiment prints its real token usage and price, and the eval suite puts a number on what verification costs.

## What the notebooks need

1. **Python 3.10 or newer** with the course requirements (`pip install -r requirements.txt` from the repository root, or the root `.venv`).
2. **An Anthropic API key.** Copy `.env.example` at the repository root to `.env` and fill in `ANTHROPIC_API_KEY=...`. The file is git-ignored. Never paste a key into a notebook cell: the repository's checks reject any notebook that contains something that looks like one. On Google Colab, store the key in the Secrets panel under the same name.
3. **Claude Code** for the two labs: `npm install -g @anthropic-ai/claude-code`, then `claude` inside the `M6 - Agentic AI 2/lab/` folder. The labs work with a Claude subscription or with the same API key.
4. **A small budget.** A full run of one notebook costs between about half a dollar and a few dollars; each cell prints what it spent. Main agents use `claude-opus-5`, workers, judges and routers use `claude-sonnet-5`. Override the model ids with `HARNESS_MODEL` and `HARNESS_WORKER_MODEL` in `.env`.

Without a key the setup cell of every notebook stops with one sentence saying what to do. Nothing else runs.

## The `harness/` package

Plain Python on top of the SDK, written to be read in one sitting. Each file is one piece of a harness and none is longer than about two hundred lines.

| File | Piece | What it holds |
|---|---|---|
| `client.py` | the engine | `load_client()` (key from `.env`, the environment or Colab secrets, never printed), model ids, prices, `cost_usd()` |
| `tools.py` | tools | the `@tool` decorator (a JSON schema from a signature and docstring), `ToolRegistry`, risk levels, `deny_risk`, `allow_all` |
| `repo_tools.py` | this module's tools | `list_files`, `read_file` (rooted at the repository, refusing `.env`, `.git`, `.venv`, hiding local scratch), `write_note`, `read_notes`, `run_shell` (danger) |
| `hooks.py` | guardrails | `Hooks(before_tool, after_tool, validate_answer)`, `deny_paths`, `truncate_result`, `require_sources` |
| `loop.py` | the loop | `Agent.run()`: gather context, take action, verify, repeat; stop conditions done, max turns, budget, refusal; structured output |
| `trace.py` | observability | `Trace` and `Event`: every model call with real token counts, every tool call, denial and validator note |
| `evals.py` | evals | `EvalCase` from `evals/cases.yaml`, graders, `run_evals`, `compare`, reports with pass rate and cost |
| `cli.py` | the terminal | `python -m harness ask`, `eval`, `show` |

Minimal use, from this folder:

```python
from harness import Agent, load_client, list_files, read_file, MAIN_MODEL

client = load_client()
agent = Agent(client, model=MAIN_MODEL, tools=[list_files, read_file],
              system="Answer from the repository and name the file you used.")
result = agent.run("Which licence does this repository use?")
print(result.answer)
result.trace.show()
print(result.usage, result.cost_usd)
```

From the terminal:

```bash
python -m harness ask "Which licence does this repository use?"
python -m harness eval evals/cases.yaml --config all --out results.json
python -m harness show results.json
```

## Evals, tests and CI

- `evals/cases.yaml` holds the eval suite: factual cases about the repository, each with the file that proves the answer, and trap cases the repository cannot answer, where the right result is `found: false` in the agent's structured answer.
- `tests/` holds pytest unit tests for the package (schemas, path guards, hooks, permissions, graders) that run without a key, plus one live test that is skipped without one.
- `.github/workflows/harness.yml` runs the unit tests on every change to the package and runs the eval suite when the repository secret `ANTHROPIC_API_KEY` is present, publishing the scoreboard to the job summary. The Module 5 notebooks are executed in CI by the `module-5` job of `notebooks.yml` under the same condition.

## The `lab/` project

A small project for Claude Code with its configuration committed on purpose: `CLAUDE.md`, skills in `.claude/skills/`, subagents in `.claude/agents/`, hooks and permission rules in `.claude/settings.json`, an MCP server in `.mcp.json`, and sample documents in `docs/`. Open a terminal in `lab/`, run `claude --add-dir ../..` so the subagents may read the wider repository, and follow the two lab guides. Personal settings (`settings.local.json`) and hook logs stay out of git.

## Safety rules that the code enforces

- The key is read only by `load_client()` and the notebooks' setup cells. It is passed to the SDK explicitly and never exported, printed or written.
- `read_file` refuses any path outside the repository and any credentials file, and says so; the refusal is itself a lesson in guardrails.
- Tools carry a risk level. `run_shell` is `danger` and the default permission denies it before it runs.
- The repository's checks reject notebooks that contain key-shaped strings, and the full git history is scanned for secrets on every push.

## Rebuilding the decks

The decks are generated: `.venv/bin/python scripts/decks/agentic/build_all.py` from the repository root. Slides read their code from the files in this folder, so editing a file and rebuilding updates the slide.
