# Fontys Tech Exercises

[![CI](https://github.com/maglionejm/fontys-tech-exercises/actions/workflows/ci.yml/badge.svg)](https://github.com/maglionejm/fontys-tech-exercises/actions/workflows/ci.yml)
[![Notebooks execute](https://github.com/maglionejm/fontys-tech-exercises/actions/workflows/notebooks.yml/badge.svg)](https://github.com/maglionejm/fontys-tech-exercises/actions/workflows/notebooks.yml)
[![Course site](https://github.com/maglionejm/fontys-tech-exercises/actions/workflows/pages.yml/badge.svg)](https://maglionejm.github.io/fontys-tech-exercises/)
[![Python 3.10+](https://img.shields.io/badge/python-3.10%2B-1E5EF3.svg)](requirements.txt)
[![License: MIT](https://img.shields.io/badge/license-MIT-0A2540.svg)](LICENSE)

A hands-on Python course for learning data analytics, machine learning, natural language processing, generative AI, AI agents and building software with coding agents, from zero. Six modules, sixteen notebooks, sixteen teaching decks, and one guiding principle: **keep it simple**. Every notebook balances short theory blocks with immediate practice, explains every technical term the first time it appears, and ends with exercises plus worked solutions.

The notebooks run **in Google Colab with one click** or **locally**, and all datasets load automatically from public sources. Modules 1 to 4 need no accounts and no API keys; the agent modules (M5 and M6) call real language models and need your own Anthropic API key.

**Course site:** [maglionejm.github.io/fontys-tech-exercises](https://maglionejm.github.io/fontys-tech-exercises/) tells the story of the dataset behind the course, shows example outputs from every module, and runs the course's final model in your browser.

## Start here

| You are | Do this |
|---|---|
| **A student** | Click an *Open in Colab* badge below, choose **Runtime > Run all**, read top to bottom. Start with M1 notebook 1. |
| **A teacher** | Read the [course site](https://maglionejm.github.io/fontys-tech-exercises/) for the storyline, then teach from the decks in each module's `slides/` folder alongside the notebooks and examples. |
| **A contributor** | Read [CONTRIBUTING.md](CONTRIBUTING.md), run `make setup && make check`, open a pull request. |

## One dataset, nine notebooks

Every module works the same passenger list: 891 passengers of the Titanic, twelve columns, 342 survivors. Module 1 cleans and describes it. Module 2 trains a model that predicts who survives and judges it honestly on rows it never saw (test accuracy 0.838). Module 3 puts that model behind an API, into a container, into the cloud, and into an application that calls it. Three real passengers, Owen, Florence and Frankie, return in every session so the numbers always have faces.

Module 3 closes with the course's first final project rather than a lesson. Students receive 3,450 tweets labelled ironic or not, build a classifier, predict a hidden test set and write up their findings; the data, the evaluation rules and a baseline are given, the model and the analysis are theirs.

Modules 5 and 6 leave the ship. **Agentic AI 1** builds an agent step by step, from a single model call to tools, the agent loop, memory, guardrails and evals, around one running example, a study assistant; from class 3 on, each class also has a notebook that shows the same idea at full depth on real models, with token counts, costs, hooks and an eval suite. **Agentic AI 2** has students build and ship a small product by directing a coding agent: a spec, tests, a web page with one AI feature, their own tool server, and a pull request with automatic checks; two guided labs run inside Claude Code. Both modules need an `ANTHROPIC_API_KEY`; there is no simulated model.

## Course structure

### M1 - Descriptive analytics

| # | Notebook | What you learn | Open in Colab |
|---|----------|----------------|---------------|
| 1 | [Data cleaning](M1%20-%20Descriptive%20analytics/01-data-cleaning.ipynb) | Finding and fixing missing values, duplicates, wrong types, inconsistent text and outliers, with a heavy focus on loops and pandas/numpy | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/maglionejm/fontys-tech-exercises/blob/main/M1%20-%20Descriptive%20analytics/01-data-cleaning.ipynb) |
| 2 | [Descriptive statistics](M1%20-%20Descriptive%20analytics/02-descriptive-statistics.ipynb) | Describing data with numbers: central tendency, spread, distribution shape, frequencies, group comparisons and correlation. Nothing predictive | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/maglionejm/fontys-tech-exercises/blob/main/M1%20-%20Descriptive%20analytics/02-descriptive-statistics.ipynb) |
| 3 | [Visualization and dashboards](M1%20-%20Descriptive%20analytics/03-visualization-and-dashboards.ipynb) | Matplotlib, seaborn and interactive Plotly charts; chart-choice rules and design principles; static and interactive dashboards exported as shareable HTML | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/maglionejm/fontys-tech-exercises/blob/main/M1%20-%20Descriptive%20analytics/03-visualization-and-dashboards.ipynb) |

### M2 - Machine Learning

The three notebooks tell one continuous story, predicting Titanic survival, but each one is self-contained and can be run on its own. Four teaching decks, one per session, are in [`slides/`](M2%20-%20Machine%20Learning/slides/).

| # | Notebook | What you learn | Open in Colab |
|---|----------|----------------|---------------|
| 1 | [Data prep and feature engineering](M2%20-%20Machine%20Learning/01-data-prep-and-feature-engineering.ipynb) | Train/test splits and data leakage, imputation, encoding, scaling, feature engineering, and scikit-learn pipelines | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/maglionejm/fontys-tech-exercises/blob/main/M2%20-%20Machine%20Learning/01-data-prep-and-feature-engineering.ipynb) |
| 2 | [Model selection](M2%20-%20Machine%20Learning/02-model-selection.ipynb) | Comparing six models fairly with cross-validation, confusion matrices, precision/recall/F1, ROC-AUC, overfitting vs underfitting, and how to choose a model in real life | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/maglionejm/fontys-tech-exercises/blob/main/M2%20-%20Machine%20Learning/02-model-selection.ipynb) |
| 3 | [Model optimization and deployment](M2%20-%20Machine%20Learning/03-model-optimization-and-deployment.ipynb) | Hyperparameter tuning with grid and random search, saving models with joblib, wrapping the model in a Gradio web app, and deploying it free on Hugging Face Spaces | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/maglionejm/fontys-tech-exercises/blob/main/M2%20-%20Machine%20Learning/03-model-optimization-and-deployment.ipynb) |

### M3 - ML Architectures and Deployment

Goes deeper: how machine learning fits into real tech architectures, how to run models in a real cloud, and how applications actually use them. Each notebook is self-contained.

| # | Notebook | What you learn | Open in Colab |
|---|----------|----------------|---------------|
| 1 | [ML system architectures](M3%20-%20ML%20Architectures%20and%20Deployment/01-ml-system-architectures.ipynb) | The components around a model that turn it into a product: data and training pipelines, model registries, the four serving patterns (batch, real-time API, streaming, embedded), drift monitoring and the retraining loop, where ML sits in a product architecture, and build vs buy. Every component simulated with working code | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/maglionejm/fontys-tech-exercises/blob/main/M3%20-%20ML%20Architectures%20and%20Deployment/01-ml-system-architectures.ipynb) |
| 2 | [Deploying models in the cloud](M3%20-%20ML%20Architectures%20and%20Deployment/02-deploying-models-in-the-cloud.ipynb) | Turning a model into a real prediction API with FastAPI, testing it before shipping, packaging it with Docker, and deploying the same container to Google Cloud Run and AWS App Runner, with step-by-step walkthroughs, cost hygiene and cleanup | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/maglionejm/fontys-tech-exercises/blob/main/M3%20-%20ML%20Architectures%20and%20Deployment/02-deploying-models-in-the-cloud.ipynb) |
| 3 | [Consuming models from applications](M3%20-%20ML%20Architectures%20and%20Deployment/03-consuming-models-from-applications.ipynb) | The last mile: calling a model API from Python with timeouts, error handling and retries; batch prediction; a working web app that calls the model (usable inside Colab too); CORS; and how third-party AI APIs and their keys fit in. The notebook runs a real server and consumes it over real HTTP | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/maglionejm/fontys-tech-exercises/blob/main/M3%20-%20ML%20Architectures%20and%20Deployment/03-consuming-models-from-applications.ipynb) |

### M3 - Natural Language Processing

The final project: a text classification challenge on real tweets, graded on a hidden test set and on the quality of the work behind the score. Start with the one-page [guidelines](M3%20-%20Natural%20Language%20Processing/guidelines.pdf); the [module README](M3%20-%20Natural%20Language%20Processing/README.md) describes the files and the data.

| # | Notebook | What you do | Open in Colab |
|---|----------|-------------|---------------|
| 1 | [Is this tweet ironic?](M3%20-%20Natural%20Language%20Processing/irony-final-project.ipynb) | Explore 3,450 labelled tweets, build and compare text classifiers on a clean validation protocol (TF-IDF, n-grams, linear models, optionally a pretrained transformer), read your model's mistakes, predict 1,151 hidden-test tweets and write a report. The baseline is given; beating it with evidence is the project | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/maglionejm/fontys-tech-exercises/blob/main/M3%20-%20Natural%20Language%20Processing/irony-final-project.ipynb) |

### M4 - Generative AI

One lesson notebook and the module's final project.

| # | Notebook | What you learn | Open in Colab |
|---|----------|----------------|---------------|
| 1 | [Retrieval-augmented generation: the basics](M4%20-%20Generative%20AI/01-retrieval-augmented-generation.ipynb) | Why a model that answers from memory gets things wrong (closed book versus open book), the five steps of RAG built over the course's own documents, a three-sentence example of what an embedding is, word counting versus meaning-based embeddings, a hit-rate test with trap questions, what goes wrong in real systems and the rule that retrieved text is never instructions; a glossary explains every term first, and a real model answers in the last step when a key is present | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/maglionejm/fontys-tech-exercises/blob/main/M4%20-%20Generative%20AI/01-retrieval-augmented-generation.ipynb) |

The final project of the Generative AI module is a paper, not a notebook: 1,500 words on how generative AI differs from traditional AI and which approach suits a real-world problem of the student's choice, with a documented use of a generative AI tool as an appendix. The brief is built like an AI pipeline (input, architecture, AI component, evaluation, deployment) and graded on a 100-point rubric.

| What | Where | Notes |
|---|---|---|
| The full brief | [`M4 - Generative AI/README.md`](M4%20-%20Generative%20AI/README.md) | task, structure with word budgets, the AI appendix, the rubric, the hand-in rules, a checklist and starting points for sources |
| One-page guidelines | [`guidelines.pdf`](M4%20-%20Generative%20AI/guidelines.pdf) | the same, on one A4 page |
| Paper template | [`paper-template.docx`](M4%20-%20Generative%20AI/paper-template.docx) ([Markdown](M4%20-%20Generative%20AI/paper-template.md)) | the five headings, the reference list and the appendix, preformatted at 12 pt and 1.5 spacing |

### M5 - Agentic AI 1

From a single model call to an agent, in six classes, for beginners. One running example, StudyBuddy (a study assistant), gains one ability per class: a role, tools, the agent loop, memory and a searchable course guide, guardrails with a human in charge, and an eval. Each class is one deck in [`slides/`](M5%20-%20Agentic%20AI%201/slides/), every piece of code on a slide is a runnable file in [`examples/`](M5%20-%20Agentic%20AI%201/examples/), and classes 3 to 6 each include one of the four notebooks listed below. Needs an Anthropic API key in the environment. See the [module README](M5%20-%20Agentic%20AI%201/README.md).

The module closes with the course's third final project, [build your own agent](M5%20-%20Agentic%20AI%201/final-project/README.md): each student designs a small agent for a job of their own, with at least three tools, a guarded risky action, an eval and one measured improvement, in a [starter notebook](M5%20-%20Agentic%20AI%201/final-project/agent-final-project.ipynb) that ships the loop, the approval gate, the eval function and a worked example. One-page [guidelines](M5%20-%20Agentic%20AI%201/final-project/guidelines.pdf).

### M6 - Agentic AI 2

Building real software by directing a coding agent ("vibe coding", done responsibly), in six practical classes. Students build and ship one product, a Deadline Tracker: a first script from one prompt, a spec and project memory, tests that catch the bug the agent missed, a web page with one AI feature, their own skill, MCP server, hook and reviewer subagent, and finally GitHub with automatic checks and a security review. Class 5 includes the two Claude Code labs listed below. Decks in [`slides/`](M6%20-%20Agentic%20AI%202/slides/), the finished project in [`deadline-tracker/`](M6%20-%20Agentic%20AI%202/deadline-tracker/). See the [module README](M6%20-%20Agentic%20AI%202/README.md).

### Notebooks and labs of M5 and M6

Four notebooks are required parts of *Agentic AI 1* and two labs of *Agentic AI 2*. Notebooks 01 and 02 use the raw Anthropic SDK; 03 and 04 use the readable `harness/` package in the M5 folder, the full-size version of the `agentkit.py` built in class 3. They need an Anthropic API key in a git-ignored `.env` (see the [M5 README](M5%20-%20Agentic%20AI%201/README.md)).

| Belongs to | Material |
|---|---|
| M5 class 3, the agent loop | Notebook 1 |
| M5 class 4, context, memory and knowledge | Notebook 2 |
| M5 class 5, plans, structure and guardrails | Notebook 3 |
| M5 class 6, evals and teams of agents | Notebook 4 |
| M6 class 5, extending your coding agent | [Lab 2: skills and MCP](M6%20-%20Agentic%20AI%202/lab/02-lab-claude-code-skills-and-mcp.md) and [Lab 4: subagents, hooks and permissions](M6%20-%20Agentic%20AI%202/lab/04-lab-claude-code-subagents-and-teams.md) |

| # | Notebook | What you learn | Open in Colab |
|---|----------|----------------|---------------|
| 1 | [From prompts to harnesses](M5%20-%20Agentic%20AI%201/01-from-prompts-to-harnesses.ipynb) | The timeline from few-shot prompts to harness engineering, what a harness is (agent = model + harness), and the same question about this repository answered three ways on the raw SDK: a bare call, a careful system prompt, and a forty-line loop with two file tools; then the loop the SDK ships | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/maglionejm/fontys-tech-exercises/blob/main/M5%20-%20Agentic%20AI%201/01-from-prompts-to-harnesses.ipynb) |
| 2 | [Models, context, tools and skills](M5%20-%20Agentic%20AI%201/02-models-context-tools-and-skills.ipynb) | Model facts and prices from the API, real token counts and cost, context as a budget with model-written compaction and notes, tool schemas and error messages, the SKILL.md standard measured on the real tokenizer, MCP; plus the Claude Code lab on skills and MCP | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/maglionejm/fontys-tech-exercises/blob/main/M5%20-%20Agentic%20AI%201/02-models-context-tools-and-skills.ipynb) |
| 3 | [Building a harness](M5%20-%20Agentic%20AI%201/03-building-a-harness.ipynb) | The `harness/` package: the agent loop and its stop conditions, hooks and permissions on real behaviour, the five workflow patterns, an eval suite over three harness configurations with trap cases, traces and the bill, evals in CI | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/maglionejm/fontys-tech-exercises/blob/main/M5%20-%20Agentic%20AI%201/03-building-a-harness.ipynb) |
| 4 | [Sub-agents, teams and the discipline](M5%20-%20Agentic%20AI%201/04-sub-agents-teams-and-the-discipline.ipynb) | A lead that delegates to fresh workers versus a solo agent, orchestrator versus lead, a task board with a team of agents, handoffs, the failure modes measured on real usage, and the working discipline; plus the Claude Code lab on subagents, agent teams, hooks and permissions | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/maglionejm/fontys-tech-exercises/blob/main/M5%20-%20Agentic%20AI%201/04-sub-agents-teams-and-the-discipline.ipynb) |

Recommended order: M1, then M2, then M3, each top to bottom. M1 notebook 1, all of M2 and most of M3 use the same Titanic dataset, so concepts carry over naturally. The M3 project assumes M2; the M4 paper closes the Generative AI module and the M5 project closes Agentic AI 1. M5 (Agentic AI 1) and M6 (Agentic AI 2) are taken in order after M4.

## Teaching decks

Sixteen decks, each in the `slides/` folder of the module it teaches:

| Module | Decks | Structure |
|---|---|---|
| [M2 - Machine Learning](M2%20-%20Machine%20Learning/slides/) | 4, one per session | theory chapter (MIT 6.390, Andrew Ng's courses, Harvard CS109A, attributed on the slides), then practice on the Titanic |
| [M5 - Agentic AI 1](M5%20-%20Agentic%20AI%201/slides/) | 6, one per class | four chapters with an agenda: the big picture (numbers, history, real cases, a video), how it works, hands-on code read from runnable files with a plain-language recap after each example, your turn |
| [M6 - Agentic AI 2](M6%20-%20Agentic%20AI%202/slides/) | 6, one per class | the same, around one project built with a coding agent |

All decks are **generated** from Python in [`scripts/decks/`](scripts/decks/); every number and every output box comes from an executed notebook or a real run. Rebuild them with `make decks`.

## How to run

### Option A - Google Colab (zero setup)

1. Click any *Open In Colab* badge above.
2. In Colab, choose **Runtime > Run all**.

The first cell of every notebook installs anything missing (on Colab almost everything is preinstalled), and datasets download automatically.

### Option B - Locally

Requirements: Python 3.10 or newer (the repository's own environment uses 3.14) and an internet connection (datasets are downloaded from public URLs on first run).

```bash
git clone https://github.com/maglionejm/fontys-tech-exercises.git
cd fontys-tech-exercises

python3 -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt

jupyter lab
```

Open any notebook and run it top to bottom. Each notebook is independent.

Maintainers: `make setup` creates the one `.venv` at the repository root with the runtime packages and the tooling from `requirements-dev.txt`; `make help` lists every task. Point your editor's notebook kernel at `.venv/bin/python`.

## Datasets

All datasets are small, public, and load automatically:

- **Titanic passenger list** (891 rows), loaded from a public GitHub URL. Used in M1 notebook 1 and throughout M2 and M3.
- **Palmer Penguins, tips, Anscombe's quartet**, loaded through `seaborn.load_dataset()`.
- **Gapminder**, bundled with Plotly.
- **SemEval-2018 irony tweets** (4,601 tweets, split into 3,450 labelled and 1,151 hidden-test), bundled in `M3 - Natural Language Processing/data/` and downloaded from there by the notebook when it runs elsewhere. Used in the M3 final project.

## Repository layout

```
fontys-tech-exercises/
├── M1 - Descriptive analytics/            3 notebooks
├── M2 - Machine Learning/                 3 notebooks, slides/ (4 decks)
├── M3 - ML Architectures and Deployment/  3 notebooks
├── M3 - Natural Language Processing/      final project 1: starter notebook, guidelines.pdf, data/
├── M4 - Generative AI/                    1 notebook (RAG basics) + final project 2: paper brief, guidelines.pdf, template
├── M5 - Agentic AI 1/                     slides/ (6 decks), examples/, captured/, 4 notebooks with harness/, evals/, tests/, final-project/ (final project 3)
├── M6 - Agentic AI 2/                     slides/ (6 decks), examples/ per class, deadline-tracker/, lab/ (2 Claude Code labs)
├── docs/                                  the course site (GitHub Pages)
├── scripts/                               maintainer code: notebook checks, and decks/ (the deck builders)
├── .github/                               CI, notebook execution, Pages deploy, templates, CODEOWNERS, Dependabot
├── Makefile                               setup, check, test-notebooks, decks, site, clean
├── requirements.txt                       what students need
├── requirements-dev.txt                   what maintainers need
├── CONTRIBUTING.md  SECURITY.md  CODE_OF_CONDUCT.md  CHANGELOG.md
├── LICENSE                                MIT
└── .gitignore  .gitattributes  .editorconfig  ruff.toml
```

Every module folder follows the same pattern: a `README.md`, the notebooks or examples, and, where the module has decks, a `slides/` folder.

When you run the notebooks, they create an `outputs/` folder next to themselves (cleaned data, saved models, dashboards, deployment files). Those files are yours to keep or delete; the notebooks recreate them on every run, and git ignores them on purpose.

## Quality and security

- **Every notebook is executed** in a clean environment by the *Execute notebooks* workflow: on pull requests that touch notebooks, weekly, and on demand.
- **Every commit is scanned** for secrets across the full history, and a static check rejects notebooks whose code, outputs or metadata contain key patterns or local paths.
- **No secrets in the repository.** Modules 1 to 3 need no key at all. Module 5 reads `ANTHROPIC_API_KEY` from a git-ignored `.env` file (see `.env.example`) to run on real Claude models, and falls back to a deterministic stand-in without it; the checks reject any notebook containing something that looks like a key. The optional *publish to the internet* guides (Hugging Face Spaces in M2, Google Cloud and AWS in M3) use the providers' web consoles and never embed tokens. See [SECURITY.md](SECURITY.md).
- **Notebooks ship with outputs**, so every chart and table is readable on GitHub without running anything. Interactive Plotly charts render when you run the notebook.

## Contributing

Issues and pull requests are welcome, from a clearer sentence to a new exercise. [CONTRIBUTING.md](CONTRIBUTING.md) explains the conventions (absolute-beginner tone, theory then practice, Colab-first, no secrets) and the workflow. All participants follow the [code of conduct](CODE_OF_CONDUCT.md).

## License

MIT. Use, copy and adapt these materials freely for your own learning or teaching.
