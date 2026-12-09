# Final project: build your own agent

**A small agent of your own, in one notebook.** In six classes StudyBuddy grew from a single model call into an agent with tools, a loop, guardrails and an eval. In this project you do the same for a job you choose: you design the agent, give it tools, keep a human in charge of its risky action, test it, improve it once and report honestly what you found. This is the final deliverable of Module 5, Agentic AI 1. It is individual work, in English, handed in by email as described in section 5.

The brief follows the agent loop of class 3: each section below is one step of it. The one-page version is [`guidelines.pdf`](guidelines.pdf); the starter notebook is [`agent-final-project.ipynb`](agent-final-project.ipynb).

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/maglionejm/fontys-tech-exercises/blob/main/M5%20-%20Agentic%20AI%201/final-project/agent-final-project.ipynb)

## 1. Task: what you build

**An agent that does one small, concrete job with tools you wrote.** Choose a job close to you: your sports club, your part-time job, a hobby, a shared tool shed, a board-game or plant collection, a travel plan. The job fits when answering needs looking things up and combining them, and when there is one action worth guarding. If one prompt without tools could do the job, choose another.

Not allowed: a study or deadline assistant (that is StudyBuddy from class) and a canteen or menu assistant (that is the worked example in the notebook).

You do not start from an empty page. The starter notebook gives you, ready to run:

| Given in the notebook | What it is |
|---|---|
| Setup | finds your API key without showing it and creates the client |
| The toolkit | the agent loop of class 3 (`run_agent`), the approval gate of class 5 (`with_approval`), the eval of class 6 (`run_evals`), and a record of every tool call (`trace`) |
| A worked example | CanteenBuddy: data, two tools, a guarded order, a three-case eval. Every piece of the project, once, in small |
| A checklist | `check_my_agent()` prints which requirements your notebook already meets |

Expect six to eight hours of work. No new Python is needed beyond what the class examples use: dictionaries, functions, `if`, `for`.

## 2. Plan: the parts of the notebook

Parts A to E, G and H are yours. Each part says in the notebook exactly what to do; this table is the summary.

| Part | What you do | Minimum |
|---|---|---|
| **A. Design card** | Say who the agent is for, why the job needs tools, what the data and tools are, which action is risky and what the agent must never do | all seven rows filled in |
| **B. Data and tools** | Write your data in the notebook, one Python function per tool with a description for the model, and a system prompt | 8 records; 3 tools of your own; one tool that raises a helpful error; one risky tool that only pretends; each function tested on its own |
| **C. Demo runs** | Run three tasks and say for each what the agent did and whether the answer is right according to your data | one task with two or more tool calls; one where a tool returns an error |
| **D. Guardrails** | Three short experiments: the step limit, human approval of the risky tool (refused once, allowed once), and an instruction planted in your data | the three runs, each with your note on what it shows |
| **E. Eval and one improvement** | Write test cases, run them, find the cause of a failure in the trace, change one thing, run the same cases again | 6 cases, at least 1 trap and 1 hard case; scores before and after; the table and three answers |
| **F. Tokens** | Run the given cell | the numbers appear in your report |
| **G. Report** | About 400 words under five given headings: what it does, how it works, what went wrong, what you changed, limits | 350 to 450 words |
| **H. AI-use appendix** | A log of the AI help you used and a declaration | see section 3 |

## 3. Human in the loop: you and AI assistants

You may use an AI assistant (Claude, ChatGPT, Gemini, a coding assistant) to help you write and debug the code. Two conditions:

1. **You declare it** in part H: date, tool and model, what you asked, what you did with the answer, one thing the AI got wrong or that you had to correct, and one sentence stating which parts AI assisted with. If you used none, say so.
2. **You can explain every line you hand in.** The lecturer may ask you to explain any cell; code you cannot explain counts as not yours.

The design card, the notes under your experiments and the report are your own writing. AI text pasted or paraphrased there without disclosure is plagiarism under the course policy.

## 4. Evaluation: rubric (100 points)

| Criterion | What is assessed | Points |
|---|---|---|
| **Design and tools** | A job that needs an agent, described on the design card; at least 8 records and 3 tools of your own; descriptions the model can act on; a helpful error; a risky tool that only pretends; functions tested on their own. Full marks when a reader can predict from the card what the agent will do and the tools do exactly that; half for working tools around a vague job; few for renamed class code | 25 |
| **A working agent** | Three demo tasks with visible trace lines, one with several tool calls and one with a tool error, and your own check of each answer against the data. Full marks when the answers are correct and your notes say how you know | 15 |
| **Guardrails** | The step-limit run with a reasoned choice of limit; the refused and the allowed risky action, with proof that a refusal changes nothing; the planted instruction, with the tools the agent used and which defence is in the prompt and which in code | 15 |
| **Eval and improvement** | At least 6 cases with a trap and a hard case; a failure or weak answer traced to its cause; one change; the same cases run again; a reading of the two scores that knows how little six cases prove. Full marks for an honest analysis, also when the score did not go up | 25 |
| **Report and AI-use appendix** | Five headings, 350 to 450 words, in clear English, pointing at your own outputs; the token numbers; an appendix with the log, the correction and the declaration | 20 |

What the points do not cover is handled as follows. A notebook that was not run from top to bottom, or has outputs missing, loses 10 points. A notebook that shows an API key in a cell or an output loses 10 points, and the key must be replaced. An agent on a forbidden topic, or tools copied from class or from the worked example, scores 0 on *Design and tools*. A missing appendix scores 0 on its share of the last criterion and the notebook is checked for undisclosed AI text. Plagiarism is handled under the course policy. Late work follows the course policy.

A high eval score is not what is graded. An agent that fails two cases, with a clear account of why, earns more than a perfect score nobody examined.

## 5. Final answer: hand-in

| | |
|---|---|
| **Send to** | maglionejm@gmail.com |
| **Email subject, exactly** | `[M5_SURNAME_NAME \| PROJECT_AGENTIC]`, with your own surname and first name in capitals, for example `[M5_JANSEN_LUUK \| PROJECT_AGENTIC]` |
| **Attachment** | Your notebook as a **file attached to the email**, named `M5_SURNAME_NAME_PROJECT_AGENTIC.ipynb`. Links to Colab, Drive or other platforms are not accepted. In Colab: File > Download > Download .ipynb |
| **State of the notebook** | Run from top to bottom (Restart and run all) with every output visible, and no API key anywhere |
| **Who** | Individual work. One email per student; if you must resend, keep the same subject and add `v2` to the file name |

The subject line matters more than it looks: submissions are collected automatically by subject, and in earlier modules emails with a different subject were not registered and had to be resent. Copy it from this page.

## How to run the notebook

**Google Colab:** open the notebook with the badge above, or upload your copy. Open the Secrets panel (the key icon on the left), add a secret named `ANTHROPIC_API_KEY` with the key you used in class, and switch on notebook access.

**On your own computer:** open the notebook in Jupyter or VS Code. Put the key in an environment variable named `ANTHROPIC_API_KEY`, or in a `.env` file next to the notebook or in a folder above it, as in class.

The project uses `claude-haiku-5-5`, the model of the class examples. A complete project makes roughly 70 model calls and uses roughly 60,000 input tokens per full run; part F prints your own numbers. Answers differ a little between runs. That is normal, and it is one of the things your report should talk about.

## What a strong project looks like

Its design card describes a job so concrete that you can guess the tools before you read them. The tools are small and their descriptions say what comes back and what the inputs look like; the error messages tell the model what to try next, and one demo task shows the agent recovering because of such a message. The risky action is refused once and the data proves nothing changed. The eval contains a case that fails, the author opens the trace, finds the cause in a tool description, a prompt or the test itself, changes that one thing and shows the new score without overselling it. The report says what the agent cannot do and what it should never do alone.

## Checklist before you send

- Restart and run all finished without an error, and every output is visible.
- `check_my_agent()` in the last cell prints `done` on every line, and no `TODO` text is left in parts A to H.
- The agent is not a study, deadline, canteen or menu assistant, and the tools are your own.
- Parts C, D and E each have your notes; the report has the five headings and 350 to 450 words; the appendix has the log and the declaration.
- No API key appears in any cell or output.
- The file is named `M5_SURNAME_NAME_PROJECT_AGENTIC.ipynb` and is attached to an email to maglionejm@gmail.com with the exact subject `[M5_SURNAME_NAME | PROJECT_AGENTIC]`, before the deadline announced in class.

## Where to look things up

Everything the project needs was shown in class; the files are in [`../examples/`](../examples/).

| You need | Class | File |
|---|---|---|
| A tool description and a function | 2 | `c2_01_tool_schema.py`, `c2_03_two_tools.py` |
| The loop, the step limit, tool errors | 3 | `agentkit.py`, `c3_02_step_limit.py`, `c3_03_errors.py` |
| A system prompt that sets rules | 1 and 5 | `c1_02_system_prompt.py`, `c5_04_injection.py` |
| Human approval of a risky tool | 5 | `c5_03_approval.py` |
| Text from a tool is data, not orders | 5 | `c5_04_injection.py` |
| An eval with a trap case | 6 | `c6_01_evals.py` |
