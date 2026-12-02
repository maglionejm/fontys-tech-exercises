# Deck builders

Every teaching deck in this repository is generated from Python. The decks themselves live next to the material they teach, in each module's `slides/` folder; this folder holds only the code that builds them.

| Decks | Written to | Builder |
|---|---|---|
| M2 Machine Learning, 4 sessions | `M2 - Machine Learning/slides/` | `build_session_1.py` to `build_session_4.py` |
| Harness Engineering, 4 sessions | `M5 - Harness Engineering/slides/` | `build_m5_session_1.py` to `build_m5_session_4.py` |
| Agentic AI 1 and 2, 12 classes | `M5 - Agentic AI 1/slides/`, `M6 - Agentic AI 2/slides/` | `agentic/build_all.py` |

`deck_style.py` is the shared white-and-blue design system; `agentic/deckkit.py` adds code slides, flow diagrams, idea cards and sources slides on top of it. `shared_figs.py` holds charts used by more than one M2 deck.

## Rebuilding

Use the repository's single environment (`make setup` creates `.venv` at the root with python-pptx and matplotlib). Then:

```bash
make decks                                             # all twenty decks
cd scripts/decks && ../../.venv/bin/python build_session_1.py        # one M2 deck
.venv/bin/python scripts/decks/agentic/build_all.py    # the twelve Agentic AI decks, from the root
```

Never edit a `.pptx` by hand: change the builder, rebuild, commit both.

## Which deck goes with which notebook

| Module | Session | Deck | Companion notebook |
|---|---|---|---|
| M2 Machine Learning | 1 | `m2-session-1-machine-learning-fundamentals.pptx` | 01, sections 1-3 |
| M2 Machine Learning | 2 | `m2-session-2-data-prep-and-feature-engineering.pptx` | 01, sections 4-10 |
| M2 Machine Learning | 3 | `m2-session-3-model-selection-and-evaluation.pptx` | 02 |
| M2 Machine Learning | 4 | `m2-session-4-optimization-and-deployment.pptx` | 03 |
| Harness Engineering | 1 | `m5-session-1-from-prompts-to-harnesses.pptx` | 01 |
| Harness Engineering | 2 | `m5-session-2-models-context-tools-and-skills.pptx` | 02 |
| Harness Engineering | 3 | `m5-session-3-building-a-harness.pptx` | 03 |
| Harness Engineering | 4 | `m5-session-4-sub-agents-teams-and-the-discipline.pptx` | 04 |

The session 2 deck of Machine Learning pairs with notebook 01, sections 4 to 10. The Agentic AI decks pair with the example files listed in each module's README.

## What the decks contain

- **M2 Machine Learning.** One deck per session, 19 to 24 slides, in two parts: a theory chapter (frameworks from MIT 6.390, Andrew Ng's courses and Harvard CS109A / ISLR, attributed on the slides) and practice on the Titanic. Every number comes from an executed notebook.
- **Harness Engineering.** One deck per notebook: theory from Anthropic's and OpenAI's engineering posts, then what the notebook builds and the numbers it prints.
- **Agentic AI 1 and 2.** One deck per class: idea cards, diagrams and a sources slide (Anthropic, OpenAI, Google, AWS, Microsoft), then code slides that read their code from the module's `examples/` files and their output boxes from `captured/`.
