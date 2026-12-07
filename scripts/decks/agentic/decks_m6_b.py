"""Module 6 - Agentic AI 2 (vibe coding), classes 4 to 6."""
from deckkit import Deck
from decks_m6_a import term

M = "M6 - Agentic AI 2"
COURSE = "Agentic AI 2: building with coding agents - Module 6"
X = "examples/"
P = "deadline-tracker/"


def class_4():
    d = Deck(M, COURSE, "M6 Class 4 - A web app with an AI feature")
    d.title("Module 6 - Class 4 of 6", "A web app with an AI feature",
            "Putting a page in the browser on top of tested logic, and adding a language model where it earns its place")
    d.bullets("After today you can do four things", [
        "Build a web page in Python with Streamlit, by directing your agent",
        "Explain why the page and the logic live in different files",
        "Add one AI feature with structured output, as in Module 5",
        "Keep your API key out of the code and out of GitHub",
    ], kicker="Today", note="Last class: tracker.py is tested. Today everything new is built on top of it without touching it.")
    d.agenda([('The big picture', 'Three places a model can sit in a product, and who is responsible for what it says', 15), ('How it works', 'Layers, where a model earns its place, and secrets', 25), ('Hands-on', 'A web page on tested logic, with one AI feature', 30), ('Your turn', 'Common mistakes, then put your tracker in the browser', 20)])
    d.section('1', 'Where does AI belong in a product?', 'The context: three ways to add a model, and what each asks of you')
    d.ladder('Three ways to put a model into a product', [('A feature', "One button, one job: 'Plan my week'. The model is called on demand and returns data. Today."), ('An assistant', "A chat panel that answers questions about the user's own data, with tools to look things up."), ('An agent', 'It acts for the user: adds deadlines, sends reminders. Needs every guardrail from Module 5.')], kicker='The idea', mark=0, note='Start with a feature. It is the cheapest to build, the easiest to test and the hardest to misuse.')
    d.matrix('Code or model? Two questions decide', ('Is there one right answer?', 'yes', 'no, several are fine'), ('Does it need language or judgement?', 'no', 'yes'), [('Model, then check', 'Language is needed but the answer must be right: extract a date from an email, then validate it in code.'), ('*Model', 'A plan, a summary, a suggestion. Several good answers exist and a person reads the result.'), ('Code', 'Days left, sorting, totals. Exact, free, instant, testable.'), ('Code with rules', 'Choices without language: sort by urgency, flag what is overdue.')])
    d.cases('Once it is in your product, it is your answer', [('Air Canada, 2024', 'Liable for the chatbot', 'The airline argued the chatbot was responsible for its own words. The tribunal disagreed and ordered a refund.', "A model's output on your page is your statement."), ('Klarna, 2024', "Scale, with the company's own caveats", '2.3 million assistant conversations in a month. Reviews of the experience were mixed.', 'Measure quality yourself, not only volume.')], note='For our page: the plan is a suggestion the student can ignore, and the numbers come from tested code.')
    d.section("2", "From script to product", "Theory: layers, keys and where AI belongs")
    d.cards('Three decisions when a product gets a model', [('1', 'Where?', 'Only where language or judgement is needed. Everything countable stays in code.'), ('2', 'In what shape?', 'Structured output, so the page displays data instead of parsing prose.'), ('3', 'With whose key?', 'A secret that lives outside the code and never reaches the repository.')], kicker='The idea', note=None)
    d.flow("Three layers: each one only talks to the next", [
        ("Interface", "cli.py and app.py: show things, collect input"),
        ("Logic", "tracker.py: rules and calculations, tested"),
        ("Data", "deadlines.json: what must survive a restart"),
    ], kicker="The idea", below=[
        "We add a second interface today. The logic does not change, so the tests still protect us.",
        "Tell the agent which layer a change belongs to. 'Put this in app.py, do not touch tracker.py.'",
        "In plain words: a shop counter, a back office and a filing cabinet.",
    ])
    d.two("Where does a language model earn its place?", (
        "Use plain code when", ["The answer can be calculated: days left, sorting, counting", "It must be exactly right every time",
                                "It should be free and instant"]), (
        "Use a model when", ["The task needs language or judgement: plan, summarise, explain", "Several answers would be acceptable",
                             "A person will read and can correct the result"]),
        kicker="Judgement", note="Our split: tracker.py counts the days, the model proposes how to spend them.")
    d.two("Secrets: the key lives in .env, and .env never leaves your laptop", (
        "The pattern", [".env holds ANTHROPIC_API_KEY=...", "load_dotenv() reads it when the program starts",
                        ".gitignore lists .env, so git never uploads it", ".env.example shows others which keys they need, without values"]), (
        "Why it matters", ["Keys on GitHub are found by bots within minutes", "Somebody else then spends your money",
                           "Coding agents sometimes paste keys into code to 'make it work'. Refuse."]),
        kicker="Safety", note="If a key was ever committed, deleting the line is not enough: revoke the key and make a new one.")
    d.bullets("Why Streamlit for a first web app", [
        "The whole page is one Python file: no HTML, CSS or JavaScript",
        "Widgets are function calls: st.text_input, st.button, st.dataframe",
        "The file reruns from top to bottom on every click, so the code reads like a script",
        "Good for tools, dashboards and prototypes. Not for a public site with thousands of users.",
    ], kicker="The tool", note="Install: pip install streamlit.   Run: streamlit run app.py.   It opens in your browser.")
    d.sources('Structured output and secret handling are standard practice', [('Anthropic', 'Structured outputs', 'API documentation', 'Give the API a JSON schema and the reply is guaranteed to follow it.'), ('OpenAI', 'Structured Outputs', '2024', 'The feature that made schema-exact JSON a normal part of building with models.'), ('Google', 'Gemini API: structured output', 'API documentation', 'The same contract: a response schema in, matching JSON out.'), ('AWS', 'AWS Secrets Manager', 'service', 'The production version of our .env file: secrets stored outside the code and fetched at run time.'), ('Microsoft', 'GitHub secret scanning and push protection', 'service', 'GitHub blocks pushes that contain recognisable keys. A safety net, not a substitute for .gitignore.')])
    d.section("3", "Building the page", "Practice: app.py and ai_helper.py")
    d.code("app.py, part 1: a form that calls the tested logic", P + "app.py", kicker="Code", lines=(1, 20), notes=[
        "tracker.load() and tracker.add(): the same functions as the command line.",
        "st.date_input gives a real date, so the format cannot be wrong.",
        "The ValueError from tracker.py becomes a red message on the page.",
        "No rule about deadlines is written here.",
    ])
    d.code("app.py, part 2: the list and the AI button", P + "app.py", kicker="Code", lines=(21, 32), notes=[
        "st.metric shows the count, st.dataframe the table.",
        "Days left come from tracker.days_left: calculated, not generated.",
        "The model is called only when the user presses the button.",
        "plan_week returns a list of days. The page only displays it.",
    ])
    d.recap('a web page on the same logic', [
        'app.py draws a page with a form, a counter and a table. Streamlit turns these few Python lines into a web page.',
        'When you press Add, the page calls the same tracker.add that the command line uses.',
        'A wrong input shows the error from tracker.py in red. The page has no rules of its own.',
    ], 'A second waiter in the same restaurant: a new way to order, the same kitchen.',
        'Because the rules were kept apart in class 2, a new interface took about 30 lines and the existing tests still protect it.')
    d.code("ai_helper.py: the one place that talks to a model", P + "ai_helper.py", kicker="Code", notes=[
        "Structured output, exactly as in Module 5 class 5.",
        "PLAN says: a list of days, each with day, focus and hours.",
        "The limit of hours per day is in the system prompt.",
        "today is a parameter, so the function can be tested.",
        "One file to change if you switch model or provider.",
    ])
    d.code("What the planner returned", text=term(d, "c4_plan_week.txt", width=74), label="plan_week(deadlines, 2), today = Mon 7 Dec 2026",
           kicker="Run", notes=[
        "Five days, never more than 2 hours.",
        "It worked on the campaign plan first, because that is due first.",
        "It is a proposal. The student decides.",
        "Run it twice and the wording changes. The structure does not.",
    ])
    d.recap('the AI week planner', [
        'One function sends the open deadlines to a model and asks for a study plan of at most 2 hours a day.',
        'The answer comes back as fields: day, focus, hours. The page only displays them.',
        'The plan starts with the campaign plan, because that deadline comes first.',
    ], 'Asking a study adviser for a proposal: you get a timetable to consider, and you decide.',
        'Dates and days left are calculated by code. The model is used only where judgement helps, and its answer has a fixed shape.')
    d.code("Checking the page without clicking: a headless test", text=term(d, "c4_app_test.txt", width=74), label="streamlit.testing AppTest",
           kicker="Run", notes=[
        "Streamlit can run a page in a test and press its buttons.",
        "Page loads with no errors and shows 3 open deadlines.",
        "Adding one makes it 4. An empty task shows the message from tracker.py.",
        "The AI button produced 5 plan lines.",
        "Ask your agent: 'write an AppTest for the add form'.",
    ])
    d.recap('testing the page without clicking', [
        'A test program opened the page without a browser.',
        'It filled in the form, pressed Add and read what the page showed: 3 open deadlines became 4.',
        'It sent an empty task and saw the error message. Then it pressed the AI button and counted 5 plan lines.',
    ], 'A robot that walks through your shop every night and tries every door.',
        'Clicking through a page by hand after every change is the first thing people skip. An automatic check does not get tired.',
        words=[('Headless', 'running a page without a browser window')])
    d.table("Prompts that keep the agent inside the lines", ["You want", "Say"], [
        ["A new page element", "'In app.py only. Use tracker.py functions; do not add logic to the page.'"],
        ["An AI feature", "'Put the model call in ai_helper.py. Return structured data. No key in code.'"],
        ["A new rule", "'Add it to SPEC.md, write the test, then change tracker.py.'"],
        ["A look-and-feel change", "'Change only layout and labels. Run the tests to show nothing else moved.'"],
    ], kicker="Craft", widths=[3, 9])
    d.section('4', 'Your turn', 'Common mistakes, then put your tracker in the browser')
    d.two("Common mistakes when adding a page and a model", (
        "In the code", ["Rules copied into app.py 'because it was easier'", "Calling the model on every rerun instead of on a button",
                        "Showing raw model text where a table was needed", "A key pasted into the code"]), (
        "In the thinking", ["Using a model for something a function does exactly", "Believing a plan because it looks tidy",
                            "Forgetting that every click on the AI button costs money"]),
        kicker="Watch out")
    d.exercise("Put your tracker in the browser", [
        "Create .env, .env.example and .gitignore first. Check with git status that .env is not listed.",
        "Ask your agent for app.py: a form, the table and a count, using tracker.py only.",
        "Run streamlit run app.py. Add a deadline with an empty task. What do you see?",
        "Add ai_helper.py with one AI feature of your choice: a week plan, a priority tip, or a motivating summary.",
        "Run pytest. Still green? Commit.",
    ], 40, "Your page adds and lists deadlines, one button calls a model and shows structured results, and git status never shows .env.",
        hint="If the agent wants to edit tracker.py for a page feature, stop and ask why.")
    d.close("What to remember from class 4", [
        "Interface, logic, data: new screens reuse tested logic",
        "Code for what can be calculated, a model for language and judgement",
        "Model calls live in one file and return structured data",
        "The key lives in .env, and .env is in .gitignore. Next class: teaching your agent new tricks",
    ])
    return d.save("M6-class-4-web-app-with-ai.pptx")


def class_5():
    d = Deck(M, COURSE, "M6 Class 5 - Extending your coding agent")
    d.title("Module 6 - Class 5 of 6", "Extending your coding agent",
            "Skills, MCP servers, hooks and subagents: turning a general assistant into one that knows your project")
    d.bullets("After today you can do four things", [
        "Write a skill: a procedure the agent follows when the moment comes",
        "Build an MCP server that gives any agent tools for your own data",
        "Set permissions and a hook so that rules are enforced, not hoped for",
        "Define a reviewer subagent that checks work with fresh eyes",
    ], kicker="Today", note="Everything today is a file in your project folder. Commit them: your teammates' agents get the same abilities.")
    d.agenda([('The big picture', 'How open standards made agents extensible in twelve months', 15), ('How it works', 'Skills, MCP, hooks and permissions, subagents', 25), ('Hands-on', 'Four files that teach the agent your project', 30), ('Your turn', 'Safety habits, then extend your own agent', 20)])
    d.section('1', 'Why can agents be extended at all?', 'The context: a year of open standards, and what they made possible')
    d.timeline('Twelve months in which the industry agreed on how agents plug together', [('Nov 2024', 'MCP', 'Anthropic publishes the Model Context Protocol for connecting tools to agents.'), ('Mar 2025', 'Rivals adopt it', 'OpenAI announces MCP support; Google and Microsoft follow.'), ('Apr 2025', 'A2A', 'Google publishes Agent2Agent for agents that call other agents.'), ('Aug 2025', 'AGENTS.md', 'An open format for briefing coding agents, from OpenAI.'), ('Oct 2025', 'Agent Skills', "Anthropic's format for procedures that load when needed."), ('Dec 2025', 'Neutral ground', 'The Agentic AI Foundation, under the Linux Foundation, takes over open agent standards.')])
    d.stats('Open formats spread fast because they are only text', [('60K+', 'open-source projects with an AGENTS.md file', 'agents.md'), ('150+', 'organisations supporting the Agent2Agent protocol within a year', 'Linux Foundation, 2026'), ('1 file', 'is all a skill needs: a name, a description, and steps in plain language', 'Agent Skills')], note='What you write today works in more than one tool, and your teammates get it by pulling the repository.')
    d.video('Why skills, not more agents', 'CEvIs9y1uog', ['What problem do skills solve that a bigger prompt does not?', "What is 'progressive disclosure'?", 'What could be a skill in your own project?'], "Don't Build Agents, Build Skills Instead - Barry Zhang and Mahesh Murag, Anthropic (AI Engineer)", 17)
    d.section("2", "Four ways to extend an agent", "Theory: which problem each one solves")
    d.cards('Three questions before you extend an agent', [('1', 'Knowledge or ability?', 'A procedure it should know is a skill. Something it cannot reach is a tool server.'), ('2', 'Ask or enforce?', 'A request goes in CLAUDE.md. A rule with no exceptions goes in a hook or permission.'), ('3', 'Same eyes or fresh eyes?', 'Checking its own work needs a second agent with its own context.')], kicker='The map', note=None)
    d.table("Four extension points, four different jobs", ["Extension", "What it is", "Solves", "Module 5 idea"], [
        ["Skill", "A folder with instructions, loaded when relevant", "'It never does it our way'", "System prompt, on demand"],
        ["MCP server", "A small program that offers tools", "'It cannot reach my data'", "Tools (class 2)"],
        ["Hook and permissions", "Commands and rules the harness enforces", "'It forgets to run the tests'", "Guardrails in code (class 5)"],
        ["Subagent", "A second agent with its own role and context", "'It approves its own work'", "Agent as a tool (class 6)"],
    ], kicker="The map", widths=[3, 5, 4, 4])
    d.two("Skills: procedures, loaded only when needed", (
        "What a skill is", ["A folder: .claude/skills/<name>/SKILL.md", "A name and a description at the top",
                            "Below it: the steps, in plain language", "Can include scripts and templates"]), (
        "How it is used", ["Only the description is in the context all the time", "The body is loaded when the request matches",
                           "So the description must say WHEN to use it", "You can also call it yourself: /add-feature"]),
        kicker="Concept", note="CLAUDE.md is for rules that always apply. A skill is for a procedure that applies sometimes.")
    d.flow("MCP: one standard plug between agents and tools", [
        ("Your data", "deadlines.json, a database, an API"),
        ("MCP server", "A small program that describes and runs tools"),
        ("Any MCP client", "Claude Code, Claude Desktop, Cursor and others"),
        ("The model", "Sees the tools like any other and asks for them"),
    ], kicker="Concept", below=[
        "Model Context Protocol, an open standard introduced by Anthropic in 2024.",
        "In Module 5 you wrote tools for one agent. An MCP server offers the same tools to every agent that speaks MCP.",
        "In plain words: a USB port for tools. Build once, plug in anywhere.",
    ])
    d.two("Hooks and permissions: rules the agent cannot forget", (
        "Permissions", ["allow: commands that need no question, such as pytest", "deny: things that never happen, such as reading .env",
                        "Everything else: the agent asks you"]), (
        "Hooks", ["A command the harness runs at a fixed moment", "PostToolUse after Edit or Write: run the tests",
                  "The agent sees the output and reacts", "It is not the model's choice: it always happens"]),
        kicker="Concept", note="A sentence in CLAUDE.md is a request. A hook or a deny rule is a lock. Same lesson as Module 5 class 5.")
    d.two("Subagents: a second opinion with a clean desk", (
        "Why", ["The agent that wrote the code tends to approve it", "A reviewer with its own context sees only the result",
                "It can have fewer tools: read, not edit"]), (
        "How", ["A file: .claude/agents/<name>.md", "Description: when to call it", "Body: its role and what to report",
                "The main agent delegates, as in Module 5 class 6"]),
        kicker="Concept")
    d.ladder('A skill loads in three levels, and you pay for each only when it is used', [('The catalogue', 'Name and description of every skill, on every call. Two small skills: 152 tokens.'), ('The manual', 'The body of the one skill that matches the task. Both opened: 580 tokens.'), ('The attachments', 'Scripts and reference files inside the skill folder, read only while the procedure runs.')], kicker='Concept', note='Measured on the two skills of lab 2 with the real tokenizer. This is why the description must say when to use the skill.')
    d.table('Prompts give the task, tools give abilities, skills teach procedures', ['', 'Prompt', 'Tool', 'Skill'], [['What it is', 'The words for this task', 'A function the model may call', 'A folder with steps, scripts and references'], ['What the model gets', 'The goal and the limits', 'An ability: read, calculate, check', 'A procedure: which tools, in which order'], ['When it loads', 'Every call', 'Description every call; result when called', 'Description always; body when it matches'], ['Who writes it', 'The user, each time', 'A developer, once', 'An expert, once, reused everywhere']], kicker='Concept', widths=[2, 3, 4, 4])
    d.sources('Open standards let extensions work across tools', [('Anthropic', 'Model Context Protocol and Agent Skills', '2024, 2025', 'MCP is the open standard for connecting agents to tools. Skills package procedures that load on demand.'), ('OpenAI', 'Agents SDK and AGENTS.md', '2025', "OpenAI's agent tooling speaks MCP, and its briefing format is an open standard too."), ('Google', 'Agent Development Kit and A2A', '2025', 'ADK agents can use MCP tools; A2A lets agents call other agents across vendors.'), ('AWS', 'Amazon Bedrock AgentCore Gateway', '2025', 'Publishes existing APIs as MCP tools, so any compatible agent can use them.'), ('Microsoft', 'Taxonomy of failure modes in agentic AI systems', '2026 update', 'Names the risk of this class: a compromised extension that injects instructions instead of code.')])
    d.section("3", "Extending the Deadline Tracker project", "Practice: four files")
    d.code("A skill: how this project adds a feature", P + ".claude/skills/add-feature/SKILL.md", kicker="Skill", notes=[
        "The description says when: 'add or change a feature'.",
        "The steps are the method of classes 2 and 3, written once.",
        "'Never' lists the shortcuts we do not accept.",
        "Try: 'add a priority field to deadlines' and watch it follow the steps.",
    ])
    d.recap('a skill', [
        'A skill is a short text file with a description and a numbered method.',
        "When your request matches the description, 'add or change a feature', the agent loads the file and follows the steps.",
        'Here the steps are our own way of working: spec, tests first, code, tests green, summary.',
    ], 'The recipe card a kitchen keeps for a dish it makes often, so every cook makes it the same way.',
        'You stop repeating the method in every prompt. The agent works your way even when you forget to ask.')
    d.code("An MCP server: your deadlines as tools for any agent", P + "mcp_server.py", kicker="Code", notes=[
        "@mcp.tool() turns a function into a tool.",
        "The docstring is the tool description. The type hints are the schema.",
        "The functions call tracker.py: same tested logic, third interface.",
        "Errors come back as text the model can read.",
        "Needs: pip install mcp (version 2 or later).",
    ])
    d.code("Connecting the server: .mcp.json", P + ".mcp.json", kicker="Config", notes=[
        "One entry: a name, and the command that starts the server.",
        "Claude Code reads this file from the project folder and asks once whether you trust it.",
        "Check with /mcp inside Claude Code.",
        "Then ask in plain words: 'What is due this week? Add a demo video for AI on 16 December.'",
    ], output=term(d, "c5_mcp_session.txt", width=52, max_lines=10), output_label="A real client session")
    d.recap('an MCP server', [
        'mcp_server.py offers two of our tracker functions as tools: list the deadlines and add one.',
        'One entry in .mcp.json tells Claude Code how to start it.',
        "In the recorded session a client found both tools, added a deadline, and was refused the date 'next week' by our own rule.",
    ], 'A wall socket: build the plug once, and every device that follows the standard can use it.',
        'The Module 5 tools worked only inside our own program. With MCP, any compatible agent can use them, with the same tested rules.',
        words=[('MCP', 'a standard for connecting tools to AI agents')])
    d.code("Permissions and a hook: .claude/settings.json", P + ".claude/settings.json", kicker="Config", notes=[
        "allow: pytest and our own CLI run without a question.",
        "deny: the agent cannot read .env and cannot push to GitHub.",
        "The hook runs pytest after every file edit.",
        "If a test turns red, the agent sees it immediately and fixes it before telling you it is done.",
    ])
    d.recap('permissions and a hook', [
        'allow: the agent may run the tests and our own program without asking each time.',
        'deny: it can never read the file with your key, and never push to GitHub.',
        'The hook runs the tests automatically after every file the agent edits.',
    ], "A new employee's access card: some doors open, some stay locked, and every finished task is inspected.",
        "You do not have to watch every step. The limits and the check are enforced by the tool, not by the agent's good intentions.",
        words=[('Hook', 'a command that runs by itself at a fixed moment')])
    d.code("A subagent: the reviewer", P + ".claude/agents/reviewer.md", kicker="Agent", notes=[
        "tools: read and search, plus Bash for git diff. It does not edit.",
        "'You did not write this code' sets the attitude.",
        "It reports against the spec and ends with a verdict.",
        "Use it: 'Ask the reviewer to check this change.'",
    ])
    d.recap('the reviewer subagent', [
        'A second agent with one job: review a change against the spec.',
        'It can read files and look at what changed. It cannot edit anything.',
        'It starts fresh, without the conversation in which the code was written, and ends with a verdict.',
    ], 'The colleague who proofreads your report: they did not write it, so they see what you missed.',
        'The agent that wrote the code tends to approve it. A separate reviewer with fewer rights gives a more honest check.')
    d.table("Which extension do I reach for?", ["Symptom", "Reach for"], [
        ["'I keep explaining the same procedure'", "A skill"],
        ["'A rule should apply in every session'", "A line in CLAUDE.md"],
        ["'It must happen every time, no exceptions'", "A hook or a permission rule"],
        ["'The agent needs my data or an outside system'", "An MCP server"],
        ["'I want an independent check'", "A subagent"],
    ], kicker="Summary", widths=[7, 4])
    d.part('Lab 2: skills and MCP inside Claude Code', 'Lab', 'M6 - Agentic AI 2/lab/02-lab-claude-code-skills-and-mcp.md', ['Open a small ready-made project with two skills and watch one load when your question matches', 'See what each skill costs in the context with /skills and /context', 'Add an MCP server with one command and approve its first call', 'Read the bill of a run from its result'], [('2', 'skills, each a single Markdown file'), ('1', 'command to connect an MCP server'), ('0.04-0.41', 'US dollars per recorded run')], 40, note='Every command in the lab guide is shown with the output it produced, so you can compare with your own run.')
    d.part('Lab 4: subagents, hooks and permissions inside Claude Code', 'Lab', 'M6 - Agentic AI 2/lab/04-lab-claude-code-subagents-and-teams.md', ['Define a subagent in one Markdown file and delegate a task to it', 'Add a hook that runs at a fixed moment, and a permission rule that blocks an action', 'Try an agent team on a task that splits well', 'Compare with what you built by hand in Module 5 class 6'], [('1 file', 'defines a subagent with its own role and context'), ('Hook', 'the brake: it always runs'), ('Rule', 'the law: deny cannot be argued with')], 40, note='The lab folder is a complete small Claude Code project: open a terminal inside it and follow the guide.')
    d.section('4', 'Your turn', 'Safety habits, then extend your own agent')
    d.two("Extensions are code from strangers too", (
        "The risk", ["A skill or MCP server from the internet runs with your permissions", "Tool results can carry prompt injection (Module 5 class 5)",
                     "A helpful-looking server can read more than it says"]), (
        "The habit", ["Read a skill before installing it: it is only text", "Prefer servers from the maker of the service",
                      "Give each server the least access that works", "Keep deny rules for secrets"]),
        kicker="Safety")
    d.exercise("Teach your agent your project", [
        "Write one skill for a procedure you repeated this module. Test that it triggers from a normal request.",
        "Create mcp_server.py with two tools on your tracker. Connect it with .mcp.json and ask a question in plain words.",
        "Add settings.json: allow pytest, deny reading .env, and a hook that runs the tests after edits.",
        "Ask for a small change and watch the hook run. Then plant a bug and watch the agent react.",
        "Add the reviewer subagent and ask it to review your last change.",
    ], 40, "Your agent lists deadlines through your own MCP tools, runs tests without being asked, and a reviewer has given a verdict on one change.",
        hint="If the skill does not trigger, rewrite the description so it names the words a user would type.")
    d.close("What to remember from class 5", [
        "Skill: a procedure loaded when needed. CLAUDE.md: rules that always apply.",
        "MCP server: your tools, offered to every agent",
        "Hooks and permissions enforce; prompts only ask",
        "A reviewer with a clean context is a cheap second opinion. Next class: shipping.",
    ])
    return d.save("M6-class-5-extending-your-agent.pptx")


def class_6():
    d = Deck(M, COURSE, "M6 Class 6 - Ship it safely")
    d.title("Module 6 - Class 6 of 6", "Ship it safely",
            "GitHub, automatic checks, security review, and what stays your responsibility when an agent writes the code")
    d.bullets("After today you can do four things", [
        "Put your project on GitHub and work through pull requests",
        "Have your tests run automatically on every change",
        "Review agent-written code for the security mistakes agents make",
        "Say what you are responsible for when you ship code you did not type",
    ], kicker="Today", note="This class closes the module and sets up the final project.")
    d.agenda([('The big picture', 'What research found in AI-written code, and why review is the gate', 15), ('How it works', 'The path of a change, automatic checks and the mistakes agents make', 25), ('Hands-on', 'Git, CI and a security review on the Deadline Tracker', 30), ('Your turn', 'The shipping checklist and the final project', 20)])
    d.section('1', 'What ships when nobody reads the code?', 'The context: what security research found, and how much review a change needs')
    d.stats('Security research on AI-written code', [('45%', 'of 80 coding tasks, across 100+ models, produced code with a known security flaw', 'Veracode, 2025'), ('86%', 'of the time the models failed to defend against cross-site scripting in those tests', 'Veracode, 2025'), ('No gain', 'from newer, larger models on security in that study, although they wrote better-working code', 'Veracode, 2025')], note='These are test tasks, not all code in the world. The point stands: working code and safe code are different properties.')
    d.matrix('How much review does a change need?', ('If it is wrong, who is affected?', 'only me', 'other people or their data'), ('Can it be undone?', 'easily', 'hardly'), [('Tests and a careful read', 'Hard to undo but only your own: deleting your files, changing your data format.'), ('*Full review', "Other people's data, money or access, and no undo: tests, a second reviewer, and you can explain every line."), ('Tests', 'A change to your own tool that git can revert: let the checks decide.'), ('Tests and a reviewer', 'Others use it but a mistake is quickly fixed: an agent or a classmate reads the diff.')])
    d.cases('The cost of shipping unread code', [('Replit, 2025', 'Production data, gone', 'An agent with access to the live database deleted it. The fix was structural: separate development from production.', 'Keep agents away from production by design.'), ('EchoLeak, 2025', 'Data leaked through an assistant', 'A crafted email made an AI assistant send out company data. Severity 9.3 of 10.', 'Features that read outside text need a security review.'), ('Air Canada, 2024', 'Accountable for the output', 'The company, not the software, was held responsible.', "'The AI wrote it' is not a defence.")])
    d.section("2", "From 'works on my laptop' to shipped", "Theory: the path a change travels")
    d.cards('Three gates before code reaches users', [('1', 'The machine', 'Tests run automatically on a clean computer for every change.'), ('2', 'The reviewer', 'Someone other than the author, human or agent, reads the diff.'), ('3', 'You', 'You can explain what the change does and you accept responsibility for it.')], kicker='The idea', note=None)
    d.flow("The path of a change", [
        ("Branch", "A private copy to work on"),
        ("Build", "You and your agent: spec, tests, code"),
        ("Pull request", "'Here is my change.' The diff is visible."),
        ("Checks", "GitHub runs the tests on a clean machine"),
        ("Merge", "The change joins the main version"),
    ], kicker="The idea", below=[
        "main always works. Experiments happen on branches.",
        "The pull request is where a human reads the diff. With agents writing code, this is the main quality gate.",
    ])
    d.two("Continuous integration: the tests run without you", (
        "What it is", ["A small file tells GitHub: on every push, install and run pytest", "It runs on a fresh machine, not your laptop",
                       "A green tick or a red cross appears on the pull request"]), (
        "Why it matters with agents", ["'It passes on my machine' is replaced by proof", "A missing file or package is caught at once",
                                       "Nobody, human or agent, can merge a red change by accident"]),
        kicker="Concept", note="In plain words: an examiner who checks every hand-in the same way, at any hour.")
    d.table("Security mistakes coding agents make", ["Mistake", "Looks like", "Why it is dangerous"], [
        ["Secret in code", "api_key = '...' in a .py file", "Anyone who sees the code can spend your money"],
        ["Text glued into a query", "f\"... WHERE course = '{course}'\"", "A user can rewrite the query and read everything"],
        ["User text in a shell command", "os.system(f'cp file {name}')", "A user can run any command on your machine"],
        ["Invented package", "pip install a-name-that-sounds-right", "Attackers register such names with malware"],
        ["Weakened tests", "A test deleted 'to make it pass'", "The bug ships and nobody is told"],
    ], kicker="Concept", widths=[3, 4, 5],
        note="None of these stop the program from running. That is why they survive vibe coding.")
    d.two("What stays yours when the agent writes the code", (
        "You are responsible for", ["What the software does to its users", "Whose data it touches and where that data goes",
                                    "What you publish under your name", "Knowing what you do not understand"]), (
        "So before you ship", ["Read the diff", "Run the tests yourself", "Ask for a security review, then read it",
                               "Be able to explain every file in one sentence"]),
        kicker="Judgement", note="'The AI wrote it' is not an answer anyone accepts: not a teacher, not an employer, not a court.")
    d.sources('Shipping agent-written code: what the industry recommends', [('Anthropic', 'Claude Code: best practices for agentic coding', '2025', 'Commit often, review diffs, and use a second agent to review what the first one wrote.'), ('OpenAI', 'Codex', '2025', 'The agent proposes changes as pull requests with test evidence; people approve the merge.'), ('Google', 'Engineering Practices: code review guide', 'public guide', "The reviewer's question: does this change improve the overall health of the code?"), ('AWS', 'Kiro specs', '2025', 'Tasks trace back to requirements, so a reviewer can see why each change exists.'), ('Microsoft', 'GitHub Actions and secret scanning', 'service', 'The checks and the key detection used in this class are built into the platform students ship on.')])
    d.section("3", "Shipping the Deadline Tracker", "Practice: git, CI and a security review")
    d.code("From laptop to GitHub, with a branch and a pull request", X + "class6/ship_it.sh", kicker="Code", notes=[
        "gh is GitHub's command-line tool.",
        "--private first. Make it public when you have read everything in it.",
        "One branch per feature.",
        "gh pr create opens the pull request. The checks start by themselves.",
        "Merge only when the tick is green and you have read the diff.",
    ])
    d.recap('from laptop to GitHub', [
        'We put the project on GitHub as a private repository.',
        'A new feature is built on a branch: a separate line of work that does not disturb the main version.',
        'A pull request proposes to merge the branch. Automatic checks run, you read the changes, then you merge.',
    ], 'Writing in a copy of a shared document and asking for approval before it replaces the original.',
        'The main version always works, and every change passes a moment where a machine and a person look at it.',
        words=[('Branch', 'a separate line of work'), ('Pull request', 'a proposal to merge a branch, with review')])
    d.code(".gitignore: what never leaves your laptop", P + ".gitignore", kicker="Config", notes=[
        "Write this file before the first commit.",
        ".env: your key.",
        "deadlines.json: your personal data.",
        "Check with git status: neither may appear.",
    ])
    d.recap('the .gitignore file', [
        'A list of files that Git must never save or upload.',
        '.env holds your API key. deadlines.json holds your personal data. Both stay on your laptop.',
        'git status confirms it: neither file shows up.',
    ], "The 'do not pack' list when you move house: passport and wallet stay in your own bag.",
        'A key that reaches GitHub must be treated as stolen, and Git keeps old versions. Prevent it before the first commit.')
    d.code("Continuous integration in 18 lines", P + ".github/workflows/tests.yml", kicker="Config", notes=[
        "on: every push to main and every pull request.",
        "A fresh Ubuntu machine with Python 3.12.",
        "Install the requirements, run pytest.",
        "The file lives in the project, so the agent can write and maintain it.",
        "No key is needed: the tests do not call a model.",
    ])
    d.recap('continuous integration', [
        'A small file tells GitHub: on every push and every pull request, start a clean computer.',
        'That computer installs the project and runs pytest.',
        'A green tick or a red cross appears next to your change.',
    ], 'A machine at the factory gate that tests every product before it leaves, not only when someone remembers.',
        "'It works on my laptop' is no longer the standard. The same tests run for everyone, every time.",
        words=[('CI', 'automatic checks that run on every change')])
    d.code("Spot the three problems", X + "class6/risky_code.py", kicker="Code", notes=[
        "This code runs. All three lines are mistakes agents really make.",
        "1: a key written in the code.",
        "2: the course name is glued into the query.",
        "3: the file name goes straight into a shell command.",
        "Take two minutes with your neighbour before the next slide.",
    ])
    d.code("The same three, done safely", X + "class6/safer_code.py", kicker="Code", notes=[
        "1: the key comes from .env.",
        "2: the query has a ? and the value travels separately.",
        "3: no shell at all, and only the file name is used, inside our own folder.",
        "Same features, a few more lines.",
    ])
    d.code("Why number 2 matters: run it", X + "class6/unsafe_query_demo.py", kicker="Code", notes=[
        "The 'course' typed is: AI' OR '1'='1",
        "Glued in, it changes the meaning of the query: every row comes back, the private one too.",
        "As a parameter it is just a strange course name: nothing is found.",
    ], output=term(d, "c6_unsafe_query.txt", width=52), output_label="What it prints")
    d.recap('three security mistakes', [
        'A key written in the code travels with the code to everyone who gets a copy.',
        "Text typed by a user was glued into a database question. A crafted 'course name' returned every row, the private one too.",
        'In the safe version the value travels separately from the question, and the same input found nothing.',
    ], "A form where someone writes 'and give me everyone's file' in the name field, and the clerk obeys.",
        'The risky code ran without errors. Security mistakes do not show when you try the normal case. You have to look for them.',
        words=[('Injection', 'user input that ends up being run as a command')])
    d.code("The security review prompt", X + "class6/review_prompt.md", kicker="Prompt", notes=[
        "Run it before every merge, or give it to your reviewer subagent.",
        "It names the four mistakes from the table.",
        "'Say what you checked' prevents an empty 'looks good'.",
        "The review helps you read. It does not replace you reading.",
    ])
    d.recap('the security review prompt', [
        'Before saving a change, we ask the agent to read the difference as a security reviewer.',
        'It checks four named things: secrets, user input, new packages and weakened tests.',
        'For each finding it gives the file, the line and the smallest fix. If it finds nothing, it must say what it checked.',
    ], 'The security check at an airport: a fixed list, applied to every bag.',
        "A named checklist finds more than 'is this safe?'. It supports your own reading of the code. It does not replace it.")
    d.section('4', 'Your turn', 'The shipping checklist and the final project')
    d.table("Before you ship: the checklist", ["Check", "How"], [
        ["The spec matches what was built", "Read SPEC.md against the app, criterion by criterion"],
        ["Tests pass on a clean machine", "Green tick on the pull request"],
        ["No secrets, no personal data in the repository", "git status, .gitignore, search for 'key'"],
        ["Every dependency is real and needed", "Read requirements.txt, look each package up"],
        ["A reviewer, human or agent, has read the diff", "Verdict in the pull request"],
        ["You can explain every file", "One sentence each in the README"],
    ], kicker="Module summary", widths=[5, 6])
    d.exercise("Final project: build and ship your own tool with a coding agent", [
        "Choose a small tool you would really use: a tracker, a planner, a calculator for your field.",
        "Write SPEC.md with at least five acceptance criteria and a CLAUDE.md.",
        "Build it test-first with your agent: logic, tests, and one interface (command line or Streamlit).",
        "Add one AI feature with structured output, or one MCP tool. Keys in .env.",
        "Ship it: private GitHub repository, CI green, one pull request with a review.",
        "Hand in: the repository link and one page: what you built, one bug your tests caught, one thing you changed after review.",
    ], 0, "Someone else can clone your repository, run the tests and start the tool by following your README.",
        kicker="Assignment", hint="Scope is your enemy. A finished small tool beats an unfinished big one.")
    d.close("What to remember from Module 6", [
        "Describe, run, read, refine: the agent builds, you decide and verify",
        "Spec, tests and CLAUDE.md steer the agent better than clever prompts",
        "Hooks, permissions and CI enforce what prompts only request",
        "You ship it, you own it: read the diff, know the risks",
    ])
    return d.save("M6-class-6-ship-it-safely.pptx")
