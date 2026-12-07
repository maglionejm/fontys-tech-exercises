# Deck builders

Every teaching deck in this repository is generated from Python. The decks themselves live next to the material they teach, in each module's `slides/` folder; this folder holds only the code that builds them.

| Decks | Written to | Builder |
|---|---|---|
| M2 Machine Learning, 4 sessions | `M2 - Machine Learning/slides/` | `build_session_1.py` to `build_session_4.py` |
| Agentic AI 1 and 2, 12 classes | `M5 - Agentic AI 1/slides/`, `M6 - Agentic AI 2/slides/` | `agentic/build_all.py` |

`deck_style.py` is the white-and-blue design system of the M2 decks. `agentic/deckkit.py` is the design system of the Agentic AI decks: a dark editorial look in Arial with a chapter tracker, and builders for agenda, statistics, timeline, ladder, two-by-two, case, sources, code, plain-language recap (`recap`, the slide after each example) and embedded-video slides. `shared_figs.py` holds charts used by more than one M2 deck.

## Rebuilding

Use the repository's single environment (`make setup` creates `.venv` at the root with python-pptx and matplotlib). Then:

```bash
make decks                                             # all sixteen decks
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
| Agentic AI 1 | class 3 | `M5-class-3-the-agent-loop.pptx` | notebook 01 |
| Agentic AI 1 | class 4 | `M5-class-4-context-memory-knowledge.pptx` | notebook 02 |
| Agentic AI 1 | class 5 | `M5-class-5-plans-structure-guardrails.pptx` | notebook 03 |
| Agentic AI 1 | class 6 | `M5-class-6-evals-and-teams.pptx` | notebook 04 |

The session 2 deck of Machine Learning pairs with notebook 01, sections 4 to 10. The Agentic AI decks pair with the example files listed in each module's README.

## What the decks contain

- **M2 Machine Learning.** One deck per session, 19 to 24 slides, in two parts: a theory chapter (frameworks from MIT 6.390, Andrew Ng's courses and Harvard CS109A / ISLR, attributed on the slides) and practice on the Titanic. Every number comes from an executed notebook.
- **Agentic AI 1 and 2.** One deck per class, 25 to 33 slides, in four chapters announced by an agenda: *the big picture* (sourced numbers, a timeline, real incidents, a way to decide, often a video), *how it works* (the concept, with a sources slide for Anthropic, OpenAI, Google, AWS and Microsoft), *hands-on* (code slides that read their code from the module's `examples/` files and their output boxes from `captured/`) and *your turn*. The former Harness Engineering decks were retired and their content merged into these: the notebooks and labs appear as a 'required part of this class' slide with the numbers they produce. Eight decks embed a YouTube video; it plays inside PowerPoint with an internet connection, and each slide carries the link as a fallback.
