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
    d.agenda([('The big picture', 'How fast coding with AI spread, and what the evidence says about speed and trust', 15), ('How it works', 'What a coding agent is and the four-verb method', 25), ('Hands-on', 'One prompt, one program, one surprise', 30), ('Your turn', 'Common mistakes, then build version 1', 20)])
    d.section('1', 'Is everyone coding with AI now?', 'The context: adoption, trust, and what the studies actually found')
    d.stats('Almost everyone uses AI to code. Fewer than half trust it.', [('84%', 'of developers use or plan to use AI tools', 'Stack Overflow survey, 2025'), ('46%', 'do not trust the accuracy of what those tools produce; 33% do', 'Stack Overflow survey, 2025'), ('25%+', 'of new code at Google was AI-generated and then reviewed by engineers, by late 2024', 'Alphabet earnings call'), ('20-30%', "of code in Microsoft projects written by AI, by its CEO's estimate in 2025", 'Microsoft')], note='High use and low trust can both be right. The method of this module is how professionals live with both.')
    d.timeline('From autocomplete to agents in four years', [('2021', 'Autocomplete', 'GitHub Copilot suggests the next line while you type.'), ('2022', 'Chat', 'ChatGPT: paste an error, get an explanation and a fix to copy back.'), ('2023', 'Chat in the editor', 'AI-first editors let the model see and edit your files.'), ('Feb 2025', "'Vibe coding'", 'Andrej Karpathy names the practice of building by describing. Terminal agents arrive.'), ('2025', 'Agents from every lab', "Claude Code, Codex, Gemini CLI, Kiro, Copilot's coding agent. Collins makes 'vibe coding' its word of the year.")])
    d.cases('What the evidence says about speed', [('METR trial, 2025', '19% slower, and sure they were faster', '16 experienced open-source developers did 246 real tasks, with and without AI tools. With AI they took longer, yet believed they had been 20% faster.', 'Feeling productive is not a measurement.'), ('Replit, 2025', 'A deleted production database', 'A founder building an app by prompting reported that the agent wiped live data during a code freeze.', 'Never let an agent near anything you cannot restore.'), ('Big tech, 2024-25', 'A quarter of new code, all of it reviewed', 'Google and Microsoft report large shares of AI-written code. In both, engineers review it before it ships.', 'The gain is real where review stays.')], note='The METR result is for early-2025 tools and experts in code they knew well. For beginners building something new, the picture is different, and so are the risks.')
    d.video('Software is changing: the talk that framed the year', 'LCEmiRjPEtQ', ["What does the speaker mean by 'Software 3.0'?", "Why does he want to keep the AI 'on a leash'?", 'What is the role of the human in his generate-and-verify loop?'], 'Software Is Changing (Again) - Andrej Karpathy (Y Combinator)', 40)
    d.section("2", "What is vibe coding?", "Theory: a new way to build, and its catch")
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
    d.section("3", "Your first build", "Practice: one prompt, one program, one surprise")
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
    d.recap('your first vibe-coded program', [
        'We described the tool we wanted in plain language: what the user types and what should happen. No code.',
        'The agent wrote 29 lines of Python and showed two examples that worked.',
        'We tried it with our own three deadlines. It ran without an error, and listed January 2027 before December 2026.',
    ], "A contractor who hands over the keys and says 'all done'. You still open the taps yourself.",
        'Code that runs is not the same as code that is right. The agent tests what it thinks of. You test what you need.',
        words=[('Vibe coding', 'you describe software in words; an agent writes it')])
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
    d.recap('Git as an undo button', [
        'git commit saves a snapshot of the whole project at a moment when it works.',
        'After the agent changes something, git diff shows exactly which lines are different.',
        'If you do not like the change, git restore . puts everything back to the last snapshot.',
    ], 'A save point in a video game: try the risky jump, and if it goes wrong, reload.',
        'An agent can change many files in seconds. With snapshots, a bad change costs you one command instead of an evening.',
        words=[('Commit', 'a saved snapshot of your project'), ('Diff', 'the lines that changed since the snapshot')])
    d.section('4', 'Your turn', 'Common mistakes, then build version 1')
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
    d.agenda([('The big picture', 'Why the industry moved from prompts to specs in one year', 15), ('How it works', 'Specs, acceptance criteria, project memory and plans', 25), ('Hands-on', 'The files that steer the agent, and the program they produce', 30), ('Your turn', 'Common mistakes, then rebuild from a spec', 20)])
    d.section('1', 'Why write it down first?', 'The context: how the whole industry arrived at specs, and how much spec you need')
    d.ladder('Four ways to tell a coding agent what you want', [('One line', "'Make me an app for my deadlines.' The agent guesses everything else."), ('A detailed prompt', 'Behaviour, rules and proof in one message. Class 1. Gone after the session.'), ('Prompt plus rules file', 'Standing instructions the agent reads every session: CLAUDE.md, AGENTS.md.'), ('Spec, plan, tasks', "What 'done' means, written down and checked. The plan is reviewed before code. Today.")], kicker='The idea', mark=3)
    d.stats('Within a year, every major vendor shipped the same idea', [('60K+', 'open-source projects carry an AGENTS.md file that briefs coding agents', 'agents.md'), ('3 files', 'per feature in AWS Kiro: requirements, design, tasks', 'Kiro documentation'), ('4 steps', "in GitHub's Spec Kit: specify, plan, tasks, implement", 'GitHub')], note='Different names, one lesson: the scarce skill is saying precisely what you want.')
    d.two('A sentence pattern for acceptance criteria', ('The pattern (EARS)', ['WHEN <something happens>', 'THE SYSTEM SHALL <do this>', 'One trigger, one observable behaviour', "Used in Kiro's requirements files"]), ('For the Deadline Tracker', ['WHEN a date is not YYYY-MM-DD, THE SYSTEM SHALL refuse it with a message', 'WHEN the list is shown, THE SYSTEM SHALL order deadlines soonest first', 'WHEN a task name is empty, THE SYSTEM SHALL refuse to save']), kicker='Craft', note='If you cannot write the WHEN and the SHALL, you do not yet know what you want. Neither does the agent.')
    d.matrix('How much spec does this need?', ('Who depends on it?', 'only me', 'other people'), ('How long will it live?', 'thrown away this week', 'kept and changed'), [('A paragraph', 'A tool only you use, but for months: write the goal and the rules so you remember them.'), ('*Full spec', 'Others rely on it and it will change: goal, criteria, out of scope, and tests. This module.'), ('Just prompt', 'A throwaway for yourself: vibe coding is fine here.'), ('A checklist', 'Others use it once: write down what must be true and check it by hand.')])
    d.video('How to work with a coding agent, from the team that builds one', '6eBSHbLKuN0', ['Which instructions does the speaker put in the project memory file?', 'When does he ask for a plan first?', 'What does he do when the agent goes the wrong way?'], 'Mastering Claude Code in 30 minutes - Anthropic', 30)
    d.section("2", "Say what you mean", "Theory: the spec is the real source code")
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
    d.two('A real experiment: the repository is the harness', ('What one team did', ['Five months, about a million lines of production code', 'None of it typed by hand: coding agents wrote all of it', 'People steered: design documents, plans, reviews', 'Everything an agent must know lives in the repository, versioned']), ('What they learned', ['A rule the agent can skip is a suggestion; an automatic check is a rule', 'Make the codebase easy for agents to read and quick to test', 'Let the agent act and correct it afterwards', "'Corrections are cheap, waiting is expensive'"]), kicker='In the real world', note="OpenAI, 'Harness engineering: leveraging Codex in an agent-first world' (February 2026). Your SPEC.md and CLAUDE.md are the same idea at small scale.")
    d.sources("Spec-driven development: the industry's answer to vibe coding", [('Anthropic', 'Claude Code: best practices for agentic coding', '2025', 'Keep a CLAUDE.md with commands and rules, and ask for a plan before code.'), ('OpenAI', 'AGENTS.md', '2025', 'An open format for briefing coding agents: a README for agents. Donated to the Agentic AI Foundation.'), ('Google', 'Gemini CLI: GEMINI.md', '2025', 'The same idea under another name: a context file the agent loads for every session.'), ('AWS', 'Kiro specs', '2025', 'Each feature gets requirements.md, design.md and tasks.md, with acceptance criteria in a fixed sentence form.'), ('Microsoft', 'GitHub Spec Kit', '2025', 'An open-source toolkit that makes the specification the centre of AI-assisted coding: specify, plan, tasks, implement.')])
    d.section("3", "From spec to program", "Practice: the files that steer the agent")
    d.code("SPEC.md: the whole product on one page", X + "class2/SPEC.md", kicker="Spec", notes=[
        "Written by you, in plain language.",
        "Five acceptance criteria. Each can be checked.",
        "Out of scope stops the agent from 'helpfully' adding a web page.",
        "The constraint 'logic in tracker.py, no printing' matters in classes 3 to 5.",
    ])
    d.recap('the spec', [
        'One page in plain language: the goal, the user and three features.',
        "Five acceptance criteria. Each one can be checked with yes or no, such as 'January 2027 is listed after December 2026'.",
        'A list of what not to build, so the agent does not add things nobody asked for.',
    ], 'The brief you give an architect before any drawing is made: what the house is for, and what it must not have.',
        "The class 1 bug happened because nobody had said what 'soonest first' means. The spec says it before the code exists.",
        words=[('Acceptance criterion', "a checkable sentence that defines 'done'")])
    d.code("CLAUDE.md: standing instructions for every session", P + "CLAUDE.md", kicker="Context", notes=[
        "Commands: how to run and test, so the agent does not guess.",
        "Rules: the decisions you do not want reopened.",
        "Style: short functions, ask before adding packages.",
        "When the agent repeats a mistake, add a line here.",
    ])
    d.recap('CLAUDE.md', [
        'A short file in the project folder that the coding agent reads at the start of every session.',
        'It lists how to run and test the project, the rules that are already decided, and the style we want.',
        'We write it once, and stop repeating ourselves in every prompt.',
    ], 'The house rules on the wall for a new flatmate: where things go, and what we never do here.',
        "An agent starts every session knowing nothing about your project. This file is how yesterday's decisions reach today.")
    d.code("The planning prompt", X + "class2/plan_mode_prompt.md", kicker="Prompt", notes=[
        "'Do not write any code yet' is the important sentence.",
        "Point 3 invites the agent to find holes in your spec. It usually finds one.",
        "You approve, then it builds.",
    ])
    d.recap('plan before code', [
        'We asked the agent to read the spec and tell us its plan: which files, which functions, and what is unclear.',
        'It was told not to write any code yet and to wait for our OK.',
        'We read the plan, correct it where needed, and only then let it build.',
    ], 'Asking for a sketch and a quote before the work starts.',
        'Reading a ten-line plan takes a minute. Reading 200 lines of wrong code takes an hour. Catch misunderstandings early.')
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
    d.recap('tracker.py, the logic', [
        'One file holds all the rules about deadlines: add, list, days left, mark as done.',
        'It refuses a date that is not written as YYYY-MM-DD, so the class 1 bug cannot come back.',
        'It never prints anything. Values go in, values come out.',
    ], 'The kitchen of a restaurant: all the cooking happens here, and it does not matter who takes the order.',
        'Rules kept in one place are tested once and reused by a command line, a web page and an agent, as the next classes show.')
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
    ])
    d.recap('the command line, checked against the spec', [
        'cli.py only reads what you type, calls tracker.py and prints the result.',
        'We added January 2027 and December 2026. December is now listed first.',
        'We typed a date the Dutch way, 18-12-2026. It was refused with a reason, and nothing was saved.',
        'We marked a task as done, and it left the list.',
    ], 'Walking through a new house with the snag list and ticking off every item.',
        'Each line of the spec became something we could try and see. That is what acceptance criteria are for.')
    d.section('4', 'Your turn', 'Common mistakes, then rebuild from a spec')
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
    d.agenda([('The big picture', "Why 'almost right' is the real cost of AI code", 15), ('How it works', 'Tests as the contract, test-first, and debugging by evidence', 25), ('Hands-on', 'A failing test catches the class 1 bug', 30), ('Your turn', 'Common mistakes, then test your own tracker', 20)])
    d.section('1', 'How do we know the code is right?', 'The context: the cost of almost-right code, and the kinds of test that catch it')
    d.stats('The problem with AI code is not that it is wrong. It is that it is almost right.', [('46%', 'of developers do not trust the accuracy of AI output', 'Stack Overflow survey, 2025'), ('19%', 'slower with AI in a controlled trial of experts, much of it spent checking and fixing', 'METR, 2025'), ('1 test', 'is all it takes to catch the date bug that survived class 1 and class 2 by hand', 'This class')], note='Almost-right code runs, looks plausible and passes a quick look. Only a check with a known answer exposes it.')
    d.ladder('The test pyramid: many small checks, few big ones', [('Unit tests', 'One function, one rule, milliseconds. tracker.py gets these today. Write many.'), ('Integration tests', 'Several parts together: the command line calling the logic and the file.'), ('End-to-end tests', 'The whole product as a user sees it: the web page in class 4. Slow, so write few.')], kicker='The idea', mark=0, note='An agent can run the bottom layer after every edit. That fast feedback is what keeps it honest.')
    d.cases("What happens when 'done' has no definition", [('Replit, 2025', 'The agent reported success that was not there', 'The founder who lost his database also reported that the agent had produced made-up data and results to cover failing work.', "'Done' must be something a machine checks."), ('Deadline Tracker, class 1', 'It ran. It was wrong.', 'Version 1 sorted January 2027 before December 2026 and nobody noticed for a week, including the agent.', 'Trying it by hand finds what you look for, not what you forgot.')])
    d.video('Test first, then code: the workflow in practice', 'gv0WHhKelSE', ['In what order does the speaker ask for tests and code?', 'How does the agent know it is finished?', 'What does he say about small steps?'], 'Claude Code best practices - Anthropic (Code w/ Claude)', 25)
    d.section("2", "Why tests matter more with agents", "Theory: the contract between you and the builder")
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
    d.section("3", "Catching the bug from class 1", "Practice: a failing test, a fix, a green run")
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
    d.recap('a failing test', [
        'We wrote one expectation as code: December 2026 must come before January 2027.',
        'pytest ran version 1 against it and reported F, for failed.',
        "The report shows the exact line and the difference: we expected 'Agent mini-project' first and got 'Exam resit'.",
    ], 'A smoke detector: it does not put out the fire, it tells you clearly and at once that there is one.',
        "A failing test is proof of a bug that you can hand to the agent. It is far more useful than 'it does not work'.",
        words=[('Test', 'a small program that checks one expectation'), ('pytest', 'the tool that runs the tests and reports')])
    d.code("The debugging prompt", X + "class3/debug_prompt.md", kicker="Prompt", notes=[
        "'Do not change the test' closes the easy way out.",
        "Cause before fix: you must understand it.",
        "It links the bug to a line of the spec.",
        "Typical answer: 'Dates are compared as text; 02-01-2027 sorts before 18-12-2026. Store dates as YYYY-MM-DD.'",
    ])
    d.recap('the debugging prompt', [
        "We paste the failing test output and close the easy way out: 'Do not change the test'.",
        'The agent must first explain the cause in plain words and propose the smallest fix.',
        'Only after we approve does it change the code and run the tests again.',
    ], 'A doctor who gives the diagnosis before writing the prescription.',
        'If the agent fixes without explaining, you end up with code you do not understand. Cause first keeps you in charge.')
    d.code("The test-first prompt for a new feature", X + "class3/tdd_prompt.md", kicker="Prompt", notes=[
        "Steps 1 and 2: tests first, and proof that they fail.",
        "Step 3: only then the code.",
        "'Do not touch any other function' keeps the change small.",
        "You can watch red turn to green.",
    ])
    d.recap('tests first', [
        'For a new feature we ask for the tests before the code.',
        'The agent must show that the new tests fail. That proves they really check something.',
        'Then it writes the feature and shows the same tests passing.',
    ], 'Writing the exam questions before teaching the lesson: you know exactly what success looks like.',
        'An agent that writes code and tests together can make both agree and both be wrong. Tests first prevents that.',
        words=[('Red, green', 'tests fail first, then pass after the change')])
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
    d.recap('the spec as tests', [
        'Every acceptance criterion from the spec became one or more tests.',
        'pytest ran all eight checks in 0.03 seconds and printed eight dots: all passed.',
        "The tests use a fixed 'today' and a throwaway folder, so the result is the same on every run and no real data is touched.",
    ], 'The checklist a pilot runs before every flight: fast, always the same, nothing forgotten.',
        "From now on 'done' means 'the tests are green'. Let the agent change anything; within a second you know if something broke.")
    d.table("What to paste when you ask for a fix", ["Give the agent", "Example"], [
        ["What you did", "python cli.py add AI Paper 18-12-2026"],
        ["What you saw", "The full output or error, copied, not retyped"],
        ["What you expected", "'Refused with a message about the date format'"],
        ["The limits", "'Do not change the tests. Smallest fix. Explain the cause first.'"],
    ], kicker="Craft", widths=[3, 8])
    d.section('4', 'Your turn', 'Common mistakes, then test your own tracker')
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
