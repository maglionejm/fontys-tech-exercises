"""Module 6 - Agentic AI 2 (vibe coding), classes 1 to 3."""
from deckkit import Deck

M = "M6 - Agentic AI 2"
COURSE = "Agentic AI 2: building with coding agents - Module 6"
X = "examples/"
P = "deadline-tracker/"


def term(d, name, width=74, max_lines=30):
    lines = d.read("captured/" + name).splitlines()[:max_lines]
    return "\n".join(row[:width] for row in lines)


def class_1():
    d = Deck(M, COURSE, "M6 Class 1 - Vibe coding")
    d.title("Module 6 - Class 1 of 6", "Vibe coding: describe, run, read, refine",
            "Building working software by directing a coding agent, and why 'it runs' is not the same as 'it is right'")
    d.bullets("After today you can do four things", [
        "Explain what a coding agent is, using the vocabulary of Module 5",
        "Get a first working program from one clear prompt",
        "Run it, read it, and find the mistake the agent did not see",
        "Use git as an undo button before and after every change",
    ], kicker="Today", note="You need: a terminal, Python, git, and a coding agent. We use Claude Code; the method works with any of them.")
    d.table("Six classes, one product: a Deadline Tracker you build and ship", ["Class", "Topic", "The product at the end of class"], [
        ["1", "Vibe coding: describe, run, read, refine", "A first script that works, with one hidden bug"],
        ["2", "Specs and context", "A clean version built from a spec"],
        ["3", "Tests and debugging", "Tests that prove it, and the bug fixed"],
        ["4", "A web app with an AI feature", "A page in the browser that plans your week"],
        ["5", "Extending your coding agent", "Your own skill, tool server and reviewer"],
        ["6", "Ship it safely", "On GitHub, checked automatically, reviewed"],
    ], kicker="The module", widths=[1, 5, 6])
    d.section("1", "What is vibe coding?", "Theory: a new way to build, and its catch")
    d.cards('Three roles in agentic coding', [('1', 'You: the client', "You say what should exist and what 'right' means. You decide."), ('2', 'The agent: the builder', 'It reads, writes and runs code quickly, in a loop, inside the limits you set.'), ('3', 'You again: the inspector', 'You run it, read it and check it against what you meant before accepting.')], kicker='The idea', note=None)
    d.quote("There's a new kind of coding I call 'vibe coding', where you fully give in to the vibes, embrace exponentials, and forget that the code even exists.",
            "Andrej Karpathy, February 2025. He meant weekend projects. The name stuck for everything.")
    d.two("Two ways to build with a coding agent", (
        "Pure vibe coding", ["Describe what you want, accept what comes back", "Never read the code", "Fast and fun",
                             "Fine for a throwaway prototype that only you use"]), (
        "Agentic engineering (this module)", ["Describe, then run, read and test what comes back", "You stay responsible for what the code does",
                                              "A little slower, far fewer surprises", "Required as soon as someone else depends on it"]),
        kicker="The idea", note="Simon Willison's line: if you reviewed, tested and understood the code, it is not vibe coding, it is software development with help.")
    d.flow("A coding agent is the agent from Module 5, with a programmer's tools", [
        ("Your goal", "'Build a tool that lists my deadlines'"),
        ("Model", "Decides the next step"),
        ("Tools", "Read files, write files, run commands, search"),
        ("Result", "File contents, test output, error messages"),
        ("Done", "It reports what it built"),
    ], kicker="The idea", loop=(3, 1, "the same loop you wrote in agentkit.py"), below=[
        "Tools you know from Module 5: now they are Read, Edit, Write and Bash on your own project folder.",
        "Guardrails you know: it asks permission before running commands or changing files.",
    ])
    d.flow("The working loop: four verbs", [
        ("Describe", "Say what you want, precisely, in small pieces"),
        ("Run", "Execute what was built. Every time."),
        ("Read", "Look at the output and the code. Is it right, not just running?"),
        ("Refine", "Say what to change, or go back to the last good version"),
    ], kicker="The method", loop=(3, 0, "small steps, one change at a time"), below=[
        "The agent is fast at Describe to code. You are needed at Run and Read.",
        "In plain words: you are the client and the building inspector. The agent is the builder.",
    ])
    d.table("The tools of the trade", ["Kind", "Examples", "Where it works"], [
        ["Terminal coding agents", "Claude Code, Codex CLI, Gemini CLI", "In your project folder, on your machine"],
        ["AI code editors", "Cursor, GitHub Copilot in VS Code, Windsurf", "Inside the editor, next to your code"],
        ["App builders in the browser", "Lovable, Replit, Bolt, v0", "In a web page, hosting included"],
    ], kicker="The landscape", widths=[3, 5, 5],
        note="Products change every few months. The method of this module does not: describe, run, read, refine.")
    d.sources('Every major lab now ships a coding agent', [('Anthropic', 'Claude Code: best practices for agentic coding', '2025', 'Explore, plan, code, commit. Give the agent a way to check its own work, such as tests.'), ('OpenAI', 'Codex', '2025', 'A coding agent for the terminal, the editor and the cloud that works on tasks in a sandbox and proposes changes.'), ('Google', 'Gemini CLI', '2025', 'An open-source terminal agent with the same loop: read files, run commands, propose edits.'), ('AWS', 'Kiro', '2025', "An agentic IDE built around specs: 'from vibe coding to viable code'."), ('Microsoft', 'GitHub Copilot coding agent', '2025', 'Assign an issue to the agent; it works on a branch and opens a pull request for review.')])
    d.section("2", "Your first build", "Practice: one prompt, one program, one surprise")
    d.bullets("Setup: a folder, a terminal, an agent", [
        ("Make an empty project folder and open a terminal in it", ["mkdir deadline-tracker && cd deadline-tracker"]),
        ("Start the coding agent in that folder", ["claude        (first time: it asks you to log in)"]),
        ("What it can see and touch", ["Only this folder, and only with your permission for edits and commands",
                                      "Read each permission request before pressing yes"]),
    ], kicker="Before we build", note="One project, one folder. Never start a coding agent in your home directory.")
    d.two("The same wish, two prompts", (
        "Vague", ["'Make me an app for my deadlines.'", "The agent must guess: web or terminal? which language? what features?",
                  "You get something. Probably not what you pictured."]), (
        "Clear", ["What it does: two commands, add and list", "Rules: one file, standard library only, data in a JSON file",
                  "Proof: 'run it with two examples and show me the output'"]),
        kicker="Craft", note="A good prompt names the behaviour, the limits and how to prove it works.")
    d.code("The prompt we will use", X + "class1/prompt_v2_clear.md", kicker="Prompt", notes=[
        "Behaviour first: what the user types and what happens.",
        "Rules keep it small enough for you to read.",
        "The last line asks for evidence, not a claim.",
        "No word about how to write the code. That is the agent's job.",
    ])
    d.code("What came back: version 1, 29 lines", X + "class1/deadlines.py", kicker="Code", notes=[
        "Read it top to bottom. You can follow every line.",
        "load: read the JSON file or start with an empty list.",
        "add: append a dictionary and save.",
        "list: sort by the due field and print.",
        "It looks right. Does it behave right?",
    ])
    d.code("Run it and read the output", text=term(d, "c1_first_version.txt"), label="terminal", kicker="Run", notes=[
        "Three deadlines, typed the way we write dates in the Netherlands.",
        "The list says the January 2027 resit comes first.",
        "It ran without an error. It is wrong.",
        "Cause: dates are stored as text, and '02-...' sorts before '11-...'.",
        "The agent never noticed, because its own two examples happened to sort correctly.",
    ])
    d.two("'It runs' and 'it is right' are different claims", (
        "What the agent checked", ["The program starts", "Its own two examples printed something plausible", "No error message"]), (
        "What only you can check", ["Is this what I meant by 'soonest first'?", "What happens with my real data?",
                                    "What happens at the edges: new year, empty list, a typo?"]),
        kicker="The lesson", note="This bug stays in the project on purpose. In class 3 a test will catch it and the agent will fix it.")
    d.code("Git: the undo button for vibe coding", X + "class1/git_safety_net.sh", kicker="Code", notes=[
        "Commit every time something works.",
        "git diff shows exactly what the agent changed.",
        "git restore . throws away a change you do not like.",
        "With checkpoints you can let the agent try bold things.",
    ])
    d.two("Common mistakes on day one", (
        "With the agent", ["One giant prompt for the whole app", "Pressing yes without reading the permission request",
                           "Asking for a fix without saying what you saw"]), (
        "With yourself", ["Not running the program after a change", "Not reading the code 'because it works'", "No commit before a big change"]),
        kicker="Watch out")
    d.exercise("Build version 1 yourself", [
        "Create the folder, run git init, start your coding agent.",
        "Give it the clear prompt from this class, in your own words.",
        "Run the program with three of your real deadlines. Include one in January.",
        "Read the code. Write one sentence per function: what does it do?",
        "Commit. Then ask for one change: 'show how many deadlines there are'. Look at git diff before you commit again.",
    ], 30, "You have two commits, you can explain every function, and you have seen with your own data whether the order is right.",
        hint="If the order is wrong, do not fix it yet. Write down what you saw. We need it in class 3.")
    d.close("What to remember from class 1", [
        "A coding agent is the Module 5 loop with tools for files and commands",
        "Describe, run, read, refine. The agent is fast at the first; you are needed for the next two.",
        "'It runs' is not 'it is right'",
        "Commit when it works. Next class: specs, so the agent builds what you mean",
    ])
    return d.save("M6-class-1-vibe-coding.pptx")


def class_2():
    d = Deck(M, COURSE, "M6 Class 2 - Specs and context")
    d.title("Module 6 - Class 2 of 6", "Specs and context",
            "Writing down what you want before the agent builds it, and giving the project a memory")
    d.bullets("After today you can do four things", [
        "Write a one-page spec with acceptance criteria",
        "Give your project standing instructions in a CLAUDE.md file",
        "Make the agent plan before it codes, and review the plan",
        "Split a program into logic and interface so it can be tested and reused",
    ], kicker="Today", note="Last class: one prompt, one script, one hidden bug. Today we stop improvising.")
    d.section("1", "Say what you mean", "Theory: the spec is the real source code")
    d.cards('Three documents steer a coding agent', [('1', 'The spec', 'What the product must do and how we will know. Written by you.'), ('2', 'The project memory', 'Commands, rules and style the agent should follow in every session.'), ('3', 'The plan', "The agent's proposal for this change. Reviewed before any code is written.")], kicker='The idea', note=None)
    d.two("The agent builds what you wrote, not what you meant", (
        "Without a spec", ["Each prompt adds a detail you forgot", "Earlier decisions get overwritten",
                           "After ten prompts nobody knows what the program should do"]), (
        "With a spec", ["One page that says what 'done' means", "The agent reads it at every step",
                        "You can check the result against it, line by line"]),
        kicker="The idea", note="In plain words: a spec is the order you hand the builder. No order, no grounds for complaint.")
    d.table("A one-page spec has six parts", ["Part", "Question it answers", "Deadline Tracker"], [
        ["Goal", "Why does this exist?", "See what is due next and how many days are left"],
        ["User", "Who uses it, where?", "One student, own laptop, no internet"],
        ["Features", "What can the user do?", "Add, list soonest first, mark as done"],
        ["Acceptance criteria", "How do we know it works?", "'2027-01-02 is listed after 2026-12-18'"],
        ["Out of scope", "What do we not build?", "Reminders, calendars, multiple users"],
        ["Constraints", "Which technical limits?", "Python, standard library, logic apart from interface"],
    ], kicker="Craft", widths=[3, 4, 6], note="Acceptance criteria are the heart. Each one is a sentence you could check with your own eyes.")
    d.two("Acceptance criteria: testable sentences", (
        "Too vague to check", ["'Dates should work properly'", "'The list is sorted nicely'", "'Handle errors well'"]), (
        "Checkable", ["'Dates are typed as YYYY-MM-DD; anything else is refused with a message'", "'A deadline on 2027-01-02 is listed after one on 2026-12-18'",
                      "'An empty task name is refused'"]),
        kicker="Craft", note="Notice the second one: it is the bug from class 1, written down as a requirement.")
    d.two("Context for a coding agent: what it knows about your project", (
        "It starts every session knowing nothing", ["Same as Module 5: the model has no memory", "It rereads files it needs, each time",
                                                   "It does not know your rules unless they are written down"]), (
        "CLAUDE.md is the project's memory", ["A plain text file in the project folder", "Loaded automatically at the start of every session",
                                             "Holds commands, rules and style", "Other agents use AGENTS.md for the same purpose"]),
        kicker="The idea", note="Keep it short. A page of rules gets followed. Ten pages get skimmed, by people and by models.")
    d.flow("Plan before code", [
        ("Spec", "What we want"),
        ("Plan", "The agent proposes files, functions and open questions"),
        ("Your review", "Cheap to change: it is only text"),
        ("Build", "Small steps, following the plan"),
        ("Check", "Against the acceptance criteria"),
    ], kicker="The method", below=[
        "Claude Code has a plan mode (Shift+Tab): the agent may read and think, not edit.",
        "A wrong plan costs a minute to correct. Wrong code costs an afternoon.",
    ])
    d.sources("Spec-driven development: the industry's answer to vibe coding", [('Anthropic', 'Claude Code: best practices for agentic coding', '2025', 'Keep a CLAUDE.md with commands and rules, and ask for a plan before code.'), ('OpenAI', 'AGENTS.md', '2025', 'An open format for briefing coding agents: a README for agents. Donated to the Agentic AI Foundation.'), ('Google', 'Gemini CLI: GEMINI.md', '2025', 'The same idea under another name: a context file the agent loads for every session.'), ('AWS', 'Kiro specs', '2025', 'Each feature gets requirements.md, design.md and tasks.md, with acceptance criteria in a fixed sentence form.'), ('Microsoft', 'GitHub Spec Kit', '2025', 'An open-source toolkit that makes the specification the centre of AI-assisted coding: specify, plan, tasks, implement.')])
    d.section("2", "From spec to program", "Practice: the files that steer the agent")
    d.code("SPEC.md: the whole product on one page", X + "class2/SPEC.md", kicker="Spec", notes=[
        "Written by you, in plain language.",
        "Five acceptance criteria. Each can be checked.",
        "Out of scope stops the agent from 'helpfully' adding a web page.",
        "The constraint 'logic in tracker.py, no printing' matters in classes 3 to 5.",
    ])
    d.code("CLAUDE.md: standing instructions for every session", P + "CLAUDE.md", kicker="Context", notes=[
        "Commands: how to run and test, so the agent does not guess.",
        "Rules: the decisions you do not want reopened.",
        "Style: short functions, ask before adding packages.",
        "When the agent repeats a mistake, add a line here.",
    ])
    d.code("The planning prompt", X + "class2/plan_mode_prompt.md", kicker="Prompt", notes=[
        "'Do not write any code yet' is the important sentence.",
        "Point 3 invites the agent to find holes in your spec. It usually finds one.",
        "You approve, then it builds.",
    ])
    d.code("tracker.py, part 1: load, save, add", P + "tracker.py", kicker="Code", lines=(1, 23), notes=[
        "No print anywhere: these functions return values.",
        "date.fromisoformat(due) refuses anything that is not YYYY-MM-DD.",
        "add returns a new list instead of changing the old one.",
        "Criteria 1 and 4 of the spec live in these lines.",
    ])
    d.code("tracker.py, part 2: days left, open items, done", P + "tracker.py", kicker="Code", lines=(24, 38), notes=[
        "days_left takes an optional 'today'. That makes it testable.",
        "open_items sorts by the due text. With YYYY-MM-DD, text order is date order.",
        "mark_done refuses a task that does not exist.",
    ])
    d.code("cli.py: the interface only talks and calls tracker.py", P + "cli.py", kicker="Code", notes=[
        "argparse turns typed words into commands.",
        "All decisions happen in tracker.py.",
        "A ValueError from the logic becomes a friendly message.",
        "In class 4 a web page will call the same tracker.py.",
    ])
    d.code("Run it against the spec", text=term(d, "c2_cli_session.txt"), label="terminal", kicker="Run", notes=[
        "January 2027 is now listed after December 2026.",
        "The Dutch date format is refused, with a reason, and nothing is saved.",
        "A done task disappears from the list.",
        "Three acceptance criteria checked by hand. Next class: by machine.",
    ], say="Captured on 2 December 2026, so 'days left' counts from that date.")
    d.two("Common mistakes with specs", (
        "In the spec", ["Describing the code instead of the behaviour", "No 'out of scope': the agent keeps adding",
                        "Criteria nobody could check"]), (
        "In the process", ["Skipping the plan because 'it is a small change'", "Changing the spec in your head but not in the file",
                           "A CLAUDE.md so long that the important rules drown"]),
        kicker="Watch out")
    d.exercise("Rebuild your tracker from a spec", [
        "Write SPEC.md for your own tracker: goal, user, three features, five acceptance criteria, out of scope.",
        "Write CLAUDE.md: commands, three rules, two style lines.",
        "Ask for a plan first. Change at least one thing in the plan before approving.",
        "Let the agent build tracker.py and cli.py. Commit.",
        "Check each acceptance criterion by hand in the terminal. Tick or cross it in the spec.",
    ], 35, "Every criterion has a tick or a cross with the command you used, and the January bug from class 1 is gone.",
        hint="Add one feature of your own to the spec, for example a priority or a note per deadline.")
    d.close("What to remember from class 2", [
        "The spec says what 'done' means. Acceptance criteria are checkable sentences.",
        "CLAUDE.md is the memory of the project: commands, rules, style",
        "Plan first: text is cheap to change, code is not",
        "Next class: turn the acceptance criteria into tests the computer runs",
    ])
    return d.save("M6-class-2-specs-and-context.pptx")


def class_3():
    d = Deck(M, COURSE, "M6 Class 3 - Tests and debugging")
    d.title("Module 6 - Class 3 of 6", "Tests and debugging",
            "Letting the computer check the agent's work, and fixing bugs by evidence instead of by hope")
    d.bullets("After today you can do four things", [
        "Read and run a pytest test",
        "Turn an acceptance criterion into a test",
        "Make the agent write the test first, then the code",
        "Debug with evidence: reproduce, find the cause, fix, prove",
    ], kicker="Today", note="Last class we checked the spec by hand. That does not scale past ten criteria or ten changes.")
    d.section("1", "Why tests matter more with agents", "Theory: the contract between you and the builder")
    d.cards('Three reasons tests matter more with agents', [('1', 'Speed', 'An agent changes more code per hour than you can reread. Tests recheck all of it in a second.'), ('2', 'A target', 'A failing test is a goal the agent can check by itself, again and again.'), ('3', 'A definition', "'Done' stops being an opinion. It means: the tests pass.")], kicker='The idea', note=None)
    d.two("An agent changes a lot of code quickly. Who checks all of it?", (
        "Without tests", ["Every change might break something that worked", "You recheck everything by hand, or you stop checking",
                          "The agent says 'done' and you have to believe it"]), (
        "With tests", ["One command checks every criterion in a second", "The agent runs it too, and sees its own mistakes",
                       "'Done' means: the tests pass"]),
        kicker="The idea", note="Tests are the evals of Module 5, for code: fixed cases, known answers, a score.")
    d.table("Anatomy of a test: arrange, act, assert", ["Part", "Meaning", "In our test"], [
        ["Arrange", "Set up a small, known situation", "Two deadlines: January 2027 and December 2026"],
        ["Act", "Call the function under test", "open_items(items)"],
        ["Assert", "State what must be true", "The first item is the December one"],
    ], kicker="Concept", widths=[2, 5, 6], note="A test is three lines of intent. If you can say the criterion in a sentence, you can test it.")
    d.flow("Test first: red, green, tidy", [
        ("Write the test", "From the acceptance criterion, before the code exists"),
        ("Red", "Run it. It must fail. Now you know the test can detect the problem."),
        ("Write the code", "The smallest change that makes it pass"),
        ("Green", "Run all tests. Everything passes."),
    ], kicker="The method", loop=(3, 0, "next criterion"), below=[
        "With an agent this is powerful: the test is a target it can check by itself, again and again.",
        "Your rule for the agent: never change a test to make it pass.",
    ])
    d.flow("Debugging by evidence", [
        ("Reproduce", "The exact input that goes wrong, and what you expected"),
        ("Capture", "Write it as a failing test"),
        ("Cause", "Ask for the root cause in plain words before any fix"),
        ("Fix", "The smallest change"),
        ("Prove", "The new test passes and the old ones still do"),
    ], kicker="The method", below=[
        "Do not say 'it is broken, fix it'. Paste the command, the output and what you expected.",
        "A fix you do not understand is a second bug waiting.",
    ])
    d.sources('Verification is the advice every lab repeats', [('Anthropic', 'Claude Code: best practices for agentic coding', '2025', 'Write tests, confirm they fail, commit them, then let the agent code until they pass, without changing the tests.'), ('OpenAI', 'Codex: AGENTS.md', '2025', 'Tell the agent how to run the tests; it is expected to run them and show the results with its change.'), ('Google', 'Engineering Practices: code review guide', 'public guide', 'Every change is reviewed, and tests are part of the change, not an afterthought.'), ('AWS', 'Kiro: agent hooks', '2025', 'Automations that fire on events such as saving a file, for example to update or run tests.'), ('Microsoft', 'GitHub Copilot coding agent', '2025', "The agent's pull request runs the project's checks, and a human reviews before merging.")])
    d.section("2", "Catching the bug from class 1", "Practice: a failing test, a fix, a green run")
    d.code("Version 1 as functions, and one test", X + "class3/test_v1.py", kicker="Code", notes=[
        "The test has a name that says what it means.",
        "Arrange: two deadlines in the order we typed them in class 1.",
        "Act: ask for the open items.",
        "Assert: December 2026 must come first.",
        "Run it with: pytest -q",
    ])
    d.code("Red: the test fails, and tells us exactly how", text=term(d, "c3_failing_test.txt", width=76), label="terminal: pytest -q", kicker="Run", notes=[
        "F means one failed test.",
        "The arrow > marks the line that failed.",
        "E shows the difference: we got 'Exam resit', we expected 'Agent mini-project'.",
        "This is evidence you can paste to the agent.",
    ])
    d.code("The debugging prompt", X + "class3/debug_prompt.md", kicker="Prompt", notes=[
        "'Do not change the test' closes the easy way out.",
        "Cause before fix: you must understand it.",
        "It links the bug to a line of the spec.",
        "Typical answer: 'Dates are compared as text; 02-01-2027 sorts before 18-12-2026. Store dates as YYYY-MM-DD.'",
    ])
    d.code("The test-first prompt for a new feature", X + "class3/tdd_prompt.md", kicker="Prompt", notes=[
        "Steps 1 and 2: tests first, and proof that they fail.",
        "Step 3: only then the code.",
        "'Do not touch any other function' keeps the change small.",
        "You can watch red turn to green.",
    ])
    d.code("The acceptance criteria as tests, part 1", P + "tests/test_tracker.py", kicker="Code", lines=(1, 24), notes=[
        "sample() builds the same two deadlines for every test.",
        "The first test is the class 1 bug, now with correct dates.",
        "today=date(2026, 12, 20) makes 'days left' repeatable.",
        "parametrize runs one test with three bad dates.",
    ])
    d.code("The acceptance criteria as tests, part 2", P + "tests/test_tracker.py", kicker="Code", lines=(25, 38), notes=[
        "pytest.raises: the test passes only if the error happens.",
        "tmp_path is a throwaway folder from pytest: no real file is touched.",
        "Six test functions, eight checks, five criteria covered.",
    ])
    d.code("Green: every criterion checked in a fraction of a second", text=term(d, "c3_passing_tests.txt"), label="terminal: pytest -q", kicker="Run", notes=[
        "Eight dots: eight checks passed.",
        "From now on, 'done' has a definition.",
        "Run this after every change the agent makes. In class 5 a hook will do it for you.",
    ])
    d.table("What to paste when you ask for a fix", ["Give the agent", "Example"], [
        ["What you did", "python cli.py add AI Paper 18-12-2026"],
        ["What you saw", "The full output or error, copied, not retyped"],
        ["What you expected", "'Refused with a message about the date format'"],
        ["The limits", "'Do not change the tests. Smallest fix. Explain the cause first.'"],
    ], kicker="Craft", widths=[3, 8])
    d.two("Common mistakes with tests", (
        "From the agent", ["Changing or deleting a test so it passes", "Tests that repeat the code instead of the requirement",
                           "Tests that can never fail"]), (
        "From you", ["Accepting 'all tests pass' without running them", "Testing only the happy path", "Fixing by retrying prompts until the error goes away"]),
        kicker="Watch out", note="Read the test diff as carefully as the code diff. A weakened test is the quietest way to ship a bug.")
    d.exercise("Test your own tracker", [
        "Copy tests/test_tracker.py into your project and run pytest -q. Note what fails with your version.",
        "For each failure decide: is my code wrong, or is my spec different? Fix the right one.",
        "Add a feature to SPEC.md: 'deadlines due within 3 days are marked URGENT'.",
        "Use the test-first prompt. Watch the new tests fail, then pass.",
        "Break something on purpose in tracker.py. Does a test notice? If not, write the missing test.",
    ], 35, "pytest is green, your new feature has at least two tests, and you have seen a test catch a bug you planted.",
        hint="urgent(item, today) returns True or False. Pass 'today' in, as days_left does.")
    d.close("What to remember from class 3", [
        "Tests are the contract: 'done' means the tests pass",
        "Red first, then green. Never weaken a test to make it pass.",
        "Debug by evidence: reproduce, capture, cause, fix, prove",
        "Next class: a web page and an AI feature on top of the same tracker.py",
    ])
    return d.save("M6-class-3-tests-and-debugging.pptx")
