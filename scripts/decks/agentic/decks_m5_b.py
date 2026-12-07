"""Module 5 - Agentic AI 1, classes 3 and 4."""
from deckkit import Deck

M = "M5 - Agentic AI 1"
COURSE = "Agentic AI 1 - Module 5"
E = "examples/"


def class_3():
    d = Deck(M, COURSE, "M5 Class 3 - The agent loop")
    d.title("Module 5 - Class 3 of 6", "The agent loop",
            "Thirty lines of Python that let a model take as many steps as a task needs, and stop")
    d.bullets("After today you can do four things", [
        "Write the agent loop from memory: call, check, run tools, repeat",
        "Explain every reason a loop should stop",
        "Send tool errors back to the model so it can correct itself",
        "Read a trace and say what the agent did and why",
    ], kicker="Today", note="Last class: one tool call by hand. Today: any number of tool calls, automatically.")
    d.agenda([('The big picture', 'How long can an agent work alone, and the patterns that came before the loop', 15), ('How it works', 'The loop, its stop conditions and its trace', 25), ('Hands-on', 'agentkit.py and four programs that use it', 30), ('Your turn', 'Common mistakes, then extend StudyBuddy', 20)])
    d.section('1', 'How far can a loop go?', 'The context: task length, the simpler patterns, and when to use the loop')
    d.stats('The loop is why agents can now work for hours', [('7 months', 'is how often the length of task an AI agent can finish has doubled, measured from 2019 to 2025', 'METR, 2025'), ('50%', "success rate defines the 'time horizon': the length of human task an agent completes half of the time", 'METR, 2025'), ('19%', 'slower: experienced developers with AI tools in a controlled trial, while believing they were 20% faster', 'METR, 2025')], note='Longer tasks mean more steps, and every step can go wrong. That is why the loop needs limits and a trace.')
    d.cards('Before the loop: five simpler patterns that often suffice', [('1', 'Chain', 'Fixed steps in a row; each call uses the previous output.'), ('2', 'Route', 'Classify the request first, then send it to the right prompt.'), ('3', 'Parallel', 'Split the work, run the calls side by side, combine.'), ('4', 'Orchestrate', 'One call plans and hands sub-tasks to worker calls.'), ('5', 'Evaluate', 'One call writes, another judges, repeat until good.')], kicker='The alternatives', note="Anthropic's 'Building effective agents' (2024) calls these workflows: your code decides the steps. Reach for the loop when they are not enough.")
    d.video('How the people who build agents think about the loop', 'D7_ipDqhtwk', ['When does the speaker say you should not build an agent?', "What does 'keep it simple' mean in practice?", "How should you think from the agent's point of view?"], 'How We Build Effective Agents - Barry Zhang, Anthropic (AI Engineer)', 15)
    d.section("2", "Why a loop?", "Theory: one question, several steps")
    d.cards('The loop in three verbs', [('1', 'Decide', 'Call the model with everything so far. It either answers or asks for tools.'), ('2', 'Act', 'Run each requested tool. Catch failures and turn them into text.'), ('3', 'Observe', 'Append the results to the messages and go round again, until done or a limit is hit.')], kicker='The mechanism', note='Reason, act, observe: the ReAct pattern (Yao et al., 2022), which all five organisations build on.')
    d.bullets("One question can need three tools in the right order", [
        ("'How many days do I have left for my Marketing campaign plan?'", []),
        ("Step 1: what is today's date?", ["get_today()"]),
        ("Step 2: when is the campaign plan due?", ["get_deadlines('Marketing')"]),
        ("Step 3: how many days lie between the two?", ["days_between(today, due)"]),
        ("Nobody told the model this order. It works it out from the question and the tool descriptions.", []),
    ], kicker="The problem", note="By hand this is six messages. We need code that keeps going until the model is done.")
    d.flow("The loop: gather, act, check, repeat", [
        ("Call the model", "Send the system prompt, the tools and every message so far"),
        ("Tool request?", "Look at stop_reason"),
        ("Run the tools", "Call our functions, catch errors"),
        ("Append results", "Add request and results to the messages"),
    ], kicker="The mechanism", loop=(3, 0, "while stop_reason is tool_use and steps remain"), below=[
        "If stop_reason is not tool_use, the model has answered: return the text.",
        "This pattern is often called ReAct: reason, act, observe, repeat (Yao et al., 2022).",
        "In plain words: a cook who tastes after every step and decides what the dish still needs.",
    ])
    d.table("A loop needs more than one way to stop", ["Stop reason", "What happened", "Who decides"], [
        ["Done", "The model answered without asking for a tool", "The model"],
        ["Step limit", "max_steps reached: the agent is going in circles or the task is too big", "Our code"],
        ["Budget", "Too many tokens or too much money spent", "Our code"],
        ["Refusal or cut-off", "The model declined, or max_tokens cut the answer", "The API"],
        ["Human says stop", "A person interrupts or denies an action (class 5)", "The user"],
    ], kicker="The mechanism", widths=[2, 6, 2], note="An agent without a step limit is a bill without a ceiling.")
    d.sources('The same loop, in every agent framework', [('Anthropic', 'Building effective agents', '2024', "Agents are 'LLMs using tools based on environmental feedback in a loop'. Keep the loop simple and the stopping conditions explicit."), ('OpenAI', 'A practical guide to building agents', '2025', 'A run is a loop that continues until an exit condition: a final answer, an error, or a maximum number of turns.'), ('Google', 'Agents (whitepaper)', '2024', 'The orchestration layer repeats: take in information, reason, act. ReAct is its first reasoning framework.'), ('AWS', 'Strands Agents', '2025', 'An open-source SDK built around a model-driven agent loop: you supply a prompt and tools, the model plans the steps.'), ('Microsoft', 'AutoGen and Microsoft Agent Framework', '2023, 2025', 'Research and production frameworks in which agents take turns, call tools and stop on a termination condition.')])
    d.section("3", "Building the loop", "Practice: agentkit.py and four programs that use it")
    d.code("The agent loop, part 1: call the model, stop when it is done", E + "agentkit.py", kicker="Code", lines=(1, 22), notes=[
        "for step in range(...): this is the step limit.",
        "Every call sends the system prompt, the tools and all messages.",
        "stats counts calls and tokens so we can see the cost.",
        "Append the model's reply before anything else.",
        "No tool request: return the text. The agent is done.",
    ])
    d.code("The agent loop, part 2: run the tools, send the results back", E + "agentkit.py", kicker="Code", lines=(22, 36), notes=[
        "One pass over the blocks: every tool_use gets run.",
        "try / except: a failing tool becomes text the model can read.",
        "show=True prints the trace line you will see all module.",
        "All results go back in one user message, then the loop repeats.",
        "Falling out of the for loop means the step limit was hit.",
    ])
    d.recap('the agent loop', [
        'run_agent calls the model and looks at the reply.',
        'If the model asks for tools, the loop runs them, sends the results back and calls the model again.',
        'If the model answers in plain text, the loop stops and returns that answer.',
        'If this takes more than six rounds, the loop stops anyway.',
    ], 'A cook working through a dish: taste, decide the next step, do it, taste again, until it is ready or time is up.',
        'These few lines are the whole engine of an agent. Every agent product has a loop like this inside.',
        words=[('Loop', 'code that repeats until a condition is met'), ('Step limit', 'the maximum number of rounds')])
    d.code("Our tools for the rest of the module: studybuddy.py", E + "studybuddy.py", kicker="Code", lines=(1, 18), notes=[
        "Three plain functions and their descriptions.",
        "get_today is fixed to Monday 7 December 2026 so that everyone in class gets the same answers.",
        "get_deadlines raises an error for an unknown course. Watch what the loop does with it.",
    ])
    d.code("Example 1: one question, three tool calls, one answer", E + "c3_01_loop.py", kicker="Code", notes=[
        "run_agent is all we call.",
        "Step 1: the model asked for two tools at once. That is allowed.",
        "Step 2: it used both results as inputs for the third tool.",
        "Then it stopped by itself and answered.",
    ], output=d.out("c3_01_loop.txt"))
    d.recap('one question, three tool calls', [
        'We asked: how many days are left for my Marketing campaign plan?',
        "Round 1: the model asked for today's date and for the Marketing deadlines, both at once.",
        'Round 2: with both dates in hand, it asked for the number of days between them. The tool said 4.',
        'Round 3: it had everything it needed, so it answered. Nobody told it which steps to take.',
    ], "An assistant who checks the calendar, then the planner, then counts the days, before saying 'four'.",
        'This is the moment a chatbot becomes an agent: the model decides the steps and the loop carries them out.')
    d.bullets("Reading a trace: what did the agent do, and why?", [
        ("step 1: get_today() -> 2026-12-07, Monday", ["It needs today's date before it can count days."]),
        ("step 1: get_deadlines('Marketing') -> Campaign plan, due 2026-12-11; Peer review, ...", ["Same step: the two lookups do not depend on each other."]),
        ("step 2: days_between('2026-12-07', '2026-12-11') -> 4", ["It picked the campaign plan, not the peer review, and copied both dates exactly."]),
        ("ANSWER: You have 4 days left ...", ["Every fact in the answer can be traced to a tool result."]),
    ], kicker="Concept", note="A trace is the agent's logbook. When an answer is wrong, the trace shows which step went wrong.")
    d.code("Example 2: a step limit", E + "c3_02_step_limit.py", kicker="Code", notes=[
        "With max_steps = 1 the agent runs its first tools and is stopped before it can answer.",
        "With 6 it finishes in 3 model calls.",
        "Tokens in: 609 for one call, 2,373 for three. Every step resends the whole history.",
    ], output=d.out("c3_02_step_limit.txt", max_lines=13))
    d.recap('a step limit', [
        'Same question, run twice.',
        'Allowed one round, the agent fetched the dates and was cut off before it could answer.',
        'Allowed six rounds, it finished in three.',
        'One round read 609 tokens. Three rounds read 2,373, because each round resends everything so far.',
    ], 'A taxi meter with a maximum fare: the ride ends at the limit, wherever you are.',
        'A confused agent can go round in circles, and every round costs money. A limit caps the bill.')
    d.code("Example 3: a tool fails, the model fixes its request", E + "c3_03_errors.py", kicker="Code", notes=[
        "The model asked for 'Artificial Intelligence'. Our function raised ValueError.",
        "The loop sent the error text back instead of crashing.",
        "The model read 'Known: AI, Marketing' and tried again with 'AI'.",
        "Good error messages are instructions for the model.",
    ], output=d.out("c3_03_errors.txt"))
    d.recap('a tool fails', [
        "The student said 'Artificial Intelligence'. Our tool only knows the course as 'AI', so it raised an error.",
        "The loop did not crash. It sent the error text to the model: 'Unknown course. Known: AI, Marketing'.",
        "The model read it, tried again with 'AI' and got the deadline.",
    ], "A web form that says 'the postcode needs four digits and two letters' instead of 'invalid'. You fix it and resubmit.",
        'Agents recover from mistakes when the error tells them what to do. Write error messages as instructions.')
    d.two("Write errors for the model, not for yourself", (
        "Unhelpful", ["'Error'", "'KeyError: Artificial Intelligence'", "A 40-line Python traceback",
                      "Nothing at all (the tool returns an empty string)"]), (
        "Helpful", ["Says what was wrong: 'Unknown course'", "Says what is allowed: 'Known: AI, Marketing'",
                    "Short enough to read in one glance", "Same style for every tool"]),
        kicker="Craft", note="The model can only fix what it can read. An error message is the cheapest prompt you will ever write.")
    d.code("Example 4: an agent you can chat with", E + "c3_04_chat_agent.py", kicker="Code", notes=[
        "Twelve lines around run_agent make a terminal assistant.",
        "Each question is a fresh run: this version has no memory between questions.",
        "Exercise idea: keep a history, as in class 1.",
    ], output=d.out("c3_04_chat_agent.txt", max_lines=5))
    d.recap('an agent you can chat with', [
        'The program waits for you to type a question.',
        'Each question is handed to run_agent, which uses the tools and prints the answer.',
        "Then it waits again, until you type 'quit'.",
    ], 'A help desk window: one question, one answer, next please. It does not remember the previous visitor.',
        'A few lines around the loop turn it into something a person can use. Memory is the topic of the next class.')
    d.two('You wrote the loop. The SDK also ships one.', ("What the SDK's tool runner does", ["Builds the tool description from your function's signature and docstring", 'Calls the model, runs the tools, sends the results, repeats', 'About ten lines instead of forty', 'In a recorded run: the same route and the same answer as the hand-written loop']), ('What no library decides for you', ['Which tools to offer', 'What to refuse', 'When to stop', 'What to measure and how to test']), kicker='Code', note='Writing the loop once by hand is how you learn what the library hides. Notebook 01 shows both side by side.')
    d.part('Notebook 01: the same question answered three ways', 'Notebook', 'M5 - Agentic AI 1/01-from-prompts-to-harnesses.ipynb', ['Ask a question about this repository with a bare prompt, a careful prompt, and a loop with two file tools', 'Watch only the loop produce a fact you can check, and see what that costs in tokens', "Replace your loop with the SDK's tool runner and compare", 'Do the exercises at the end: they are part of this class'], [('39', 'input tokens for the bare prompt: no fact'), ('115', 'for the careful prompt: still no fact'), ('4,113', 'for the loop with tools, in 3 model calls: the fact, with its source')], 45)
    d.section('4', 'Your turn', 'Common mistakes, then extend StudyBuddy')
    d.two("Common mistakes with loops", (
        "In the code", ["No step limit", "Letting a tool exception crash the program", "Forgetting to append the model's reply before the results",
                        "Returning one tool_result when the model asked for two tools"]), (
        "In the thinking", ["Reading only the final answer and never the trace", "Fixing a wrong answer by adding rules to the prompt before finding the wrong step",
                            "Expecting the same path every run: order and wording vary"]),
        kicker="Watch out")
    d.exercise("Extend StudyBuddy and read its trace", [
        "Add a tool add_days(start, days) to studybuddy.py that returns the date 'days' after 'start'.",
        "Ask: 'If I start today and need 10 days for the AI mini-project, do I finish before the deadline?'",
        "Write down the trace. Which tools, in which order? Was any step unnecessary?",
        "Break add_days on purpose (raise an error when days is not a number). Does the agent recover?",
        "Set max_steps to 2. What does the user see? Change the stop message so it says what was already found.",
    ], 30, "Your agent answers yes or no with the right dates, and you can explain each line of its trace to your neighbour.",
        hint="date.fromisoformat(start) + timedelta(days=int(days))")
    d.close("What to remember from class 3", [
        "The loop: call the model, run the tools it asks for, send results, repeat",
        "Always a step limit. Always catch tool errors and send them back as text.",
        "The trace is how you understand and debug an agent",
        "Next class: what the agent knows, remembers and forgets",
    ])
    return d.save("M5-class-3-the-agent-loop.pptx")


def class_4():
    d = Deck(M, COURSE, "M5 Class 4 - Context, memory and knowledge")
    d.title("Module 5 - Class 4 of 6", "Context, memory and knowledge",
            "What the agent sees on each call, how it remembers across sessions, and how it looks things up")
    d.bullets("After today you can do four things", [
        "Explain the context window and count tokens before sending",
        "Give an agent long-term memory with a file and two tools",
        "Connect an agent to documents through a search tool",
        "Shorten a long history without losing the important facts",
    ], kicker="Today", note="Last class: the loop. Every step resends everything. Today we manage that 'everything'.")
    d.agenda([('The big picture', 'Why more context is not better, and the kinds of memory an agent can have', 15), ('How it works', 'The context window, memory and knowledge behind tools', 25), ('Hands-on', 'Four programs: count, remember, search, compact', 30), ('Your turn', 'Common mistakes, then give StudyBuddy a memory', 20)])
    d.section('1', 'What should an agent know?', 'The context: limits of attention, kinds of memory, and where each fact belongs')
    d.stats('A bigger window does not mean better answers', [('0.75', 'words per token, as a rule of thumb for English. 1,000 tokens is about a page and a half', 'OpenAI documentation'), ('200K', 'tokens is a common context window: roughly a 500-page book that is reread and paid for on every call', 'Model documentation'), ('Context rot', 'the more tokens in the window, the worse the model recalls any one of them', 'Anthropic, 2025')], note='The goal is the smallest set of high-signal tokens that gets the job done, not the fullest window.')
    d.cards('Four kinds of memory, borrowed from how people remember', [('W', 'Working', 'What is on the desk right now: the messages and results of this run.'), ('E', 'Episodic', 'What happened before: earlier conversations and what was decided.'), ('S', 'Semantic', 'Facts about the world and the user: preferences, documents, the course guide.'), ('P', 'Procedural', 'How to do things: instructions, rules and skills.')], kicker='The idea', note="From cognitive science, applied to agents by Sumers et al. (2023). Only the first lives in the model's window; the other three live in files and are fetched.")
    d.matrix('Where does a piece of information belong?', ('How often is it needed?', 'every time', 'now and then'), ('How big is it?', 'small', 'large'), [('Summarise it', 'Needed always but too big: keep a short summary in the prompt and the full text behind a tool.'), ('*Search tool', 'Large and needed only sometimes: leave it outside, let the agent look it up. This is RAG.'), ('System prompt', "Small and always relevant: the rules, the role, today's date."), ('Note behind a tool', 'Small and occasional: a fact about the user, read when the question is personal.')])
    d.video('Retrieval-augmented generation in six minutes', 'T-D1OfcDW1M', ['Which two problems of language models does retrieval address?', 'What does the model receive besides the question?', 'Link it to Module 4: where did we build this?'], 'What is Retrieval-Augmented Generation (RAG)? - IBM Technology', 6)
    d.section("2", "What the model sees", "Theory: the context window is the agent's desk")
    d.cards('Three questions about what the model sees', [('1', 'What is on the desk?', 'The context window: system prompt, tools, messages, results. Limited and paid for on every call.'), ('2', 'What should be remembered?', 'Lasting facts go into a file or database that the agent reads and writes through tools.'), ('3', 'What can be looked up?', 'Documents stay outside. The agent searches them when a question needs them.')], kicker='Concept', note="Anthropic calls the first problem 'context rot': the more tokens in the window, the worse the recall.")
    d.two("The context window is everything the model can see at once", (
        "What is in it", ["The system prompt", "The descriptions of all tools", "Every message, tool request and tool result so far",
                          "The answer being written"]), (
        "Why it matters", ["It has a maximum size, counted in tokens", "Everything in it is paid for on every call",
                           "The more it holds, the easier the model overlooks things", "What is not in it does not exist for the model"]),
        kicker="Concept", note="In plain words: a desk. Only the papers on the desk can be used, and a crowded desk makes work slower.")
    d.table("Three kinds of memory, three places to keep them", ["Kind", "Lives in", "Lasts", "Example"], [
        ["Working memory", "The message list (the context window)", "One run", "The tool results of this question"],
        ["Long-term memory", "A file or database, reached with tools", "Across sessions", "'Sam studies best in the morning'"],
        ["Knowledge", "Documents, reached with a search tool", "Until the documents change", "The course guide, the resit rules"],
    ], kicker="Concept", widths=[3, 5, 3, 5],
        note="The model itself stores nothing. Memory is always something our code reads and writes.")
    d.flow("Knowledge on demand: search first, then answer", [
        ("Question", "'My resit got a 9. What mark do I receive?'"),
        ("Search tool", "The agent chooses keywords and calls search_course_guide"),
        ("Passages", "The best-matching piece of the guide comes back"),
        ("Grounded answer", "The model answers from the passage and names its source"),
    ], kicker="Concept", below=[
        "This is retrieval-augmented generation (RAG) from Module 4, now as a tool the agent decides to use.",
        "The agent can search twice with other words if the first result is not enough. A fixed pipeline cannot.",
    ], note="Source for RAG: Lewis et al. (2020).")
    d.bullets("Context engineering: decide what deserves a place on the desk", [
        ("Put in", ["The rules that always apply (system prompt)", "The few tools this task needs", "Recent messages and the results still in use"]),
        ("Keep out, fetch when needed", ["Whole documents: search them instead", "Old conversation: summarise it", "Facts about the user: store them as notes"]),
        ("Check", ["Count tokens before long calls", "Watch tokens-in per step in your trace"]),
    ], kicker="Concept", note="Prompt engineering asks 'how do I phrase it?'. Context engineering asks 'what should the model see right now?'.")
    d.sources('Context and memory are now an engineering discipline', [('Anthropic', 'Effective context engineering for AI agents', '2025', "Aim for the smallest set of high-signal tokens. Recall gets worse as the window fills: 'context rot'."), ('OpenAI', 'Agents SDK: sessions', '2025', 'Conversation history is stored and trimmed by a session object, so the application controls what is resent.'), ('Google', 'Agents (whitepaper)', '2024', 'Data stores give an agent knowledge beyond its training data: the retrieval pattern as a tool.'), ('AWS', 'Amazon Bedrock AgentCore Memory', '2025', 'Short-term session memory plus long-term strategies: semantic facts, summaries and user preferences.'), ('Microsoft', 'GraphRAG', '2024', 'Retrieval over a knowledge graph built from the documents, for questions that span many passages.')])
    d.section("3", "Memory and knowledge in code", "Practice: four small programs")
    d.code("Example 1: the context grows with every turn", E + "c4_01_tokens.py", kicker="Code", notes=[
        "Four short turns: 25, 88, 154, 175 input tokens.",
        "Each call resends all earlier turns.",
        "count_tokens tells you the size of the next call before you pay for it.",
        "In an agent, tool results grow the list even faster.",
    ], output=d.out("c4_01_tokens.txt"))
    d.recap('the context grows', [
        'We asked for four study tips, one per turn, in one conversation.',
        'The first call sent 25 tokens. The fourth sent 175, although every question was equally short.',
        'The difference is the history: all earlier questions and answers travel along each time.',
        'count_tokens told us the size of the next call, 187 tokens, before we paid for it.',
    ], 'A snowball rolling downhill: every turn adds a layer, and you carry the whole ball on each call.',
        'The context window is limited and every token in it is paid for. Long conversations need housekeeping.',
        words=[('Context window', 'everything the model can read in one call')])
    d.code("Example 2: long-term memory is a file and two tools", E + "c4_02_notes_memory.py", kicker="Code", notes=[
        "save_note and read_notes are ordinary tools.",
        "Session 1 and 2 are separate runs. They share only notes.json.",
        "The system prompt tells the agent when to save and when to read.",
        "Open notes.json: you can read and correct what the agent 'knows' about you.",
    ], output=d.out("c4_02_notes_memory.txt", max_lines=9))
    d.recap('memory in a file', [
        "Session 1: the student said 'I study best in the morning and I hate group work'. The agent saved two notes in a file.",
        'Session 2 was a completely new run. The model itself remembered nothing.',
        'Asked when to plan study blocks, the agent first read its notes and then advised mornings.',
    ], "A doctor who reads your file before you walk in. The memory is in the file, not in the doctor's head.",
        'Long-term memory in agents is ordinary storage plus tools to read and write it. You can open the file and correct it.')
    d.two("What should an agent remember?", (
        "Worth saving", ["Lasting preferences: 'prefers mornings'", "Stable facts: programme, year, language",
                         "Decisions made: 'we agreed on 2 hours a day'"]), (
        "Not worth saving", ["One-off details of a single question", "Anything sensitive the user did not ask you to keep",
                             "Guesses the model made about the user"]),
        kicker="Craft", note="Memory the user cannot see or correct is a liability. Keep it in a readable file and say what you store.")
    d.code("Example 3: knowledge through a search tool", E + "c4_03_search_tool.py", kicker="Code", lines=(1, 26), notes=[
        "DOCS stands for any document collection.",
        "The search is deliberately simple: count shared words. Module 4 showed better ways.",
        "The agent wrote the query itself, twice, with different words.",
        "The answer cites its section: [resit].",
    ], output=d.out("c4_03_search_tool.txt", max_lines=7))
    d.recap('a search tool', [
        'The question was about a resit mark. The model was never trained on our course guide.',
        'It wrote its own search words and called the search tool.',
        'The tool returned the resit section. The model answered from it, 8.0 and not 9, and named the section it used.',
    ], 'An open-book exam: you do not memorise the rules, you look them up and quote the page.',
        'This is how an agent answers from your documents instead of from memory, and shows where the answer came from.',
        words=[('Retrieval', 'finding the right text before answering')])
    d.code("Example 4: summarise the old part of a long history", E + "c4_04_trim_history.py", kicker="Code", notes=[
        "compact() keeps the last two messages and replaces the rest with a two-sentence summary.",
        "8 messages become 4.",
        "The exam date survived. 'Prefers mornings' is still there because it was recent.",
        "Risk: the summary can drop a detail. Decide what must never be lost and save it as a note.",
    ], output=d.out("c4_04_trim_history.txt"))
    d.recap('summarising old history', [
        'We had a conversation of eight messages.',
        'compact() asked the model to summarise the six oldest in two sentences, and kept the last two as they were.',
        'Eight messages became four, and the model could still say that the exam is on 18 December.',
    ], 'Meeting minutes: you do not replay the whole meeting, you read the summary and carry on.',
        'Summarising keeps long conversations affordable. The price: a summary can drop a detail, so save what must not be lost.')
    d.table("Which tool for which problem?", ["Problem", "Technique", "Cost"], [
        ["The chat is getting long", "Summarise old turns (example 4)", "One extra call; details can be lost"],
        ["The agent should know me next week", "Notes file with save and read tools (example 2)", "A file to manage and protect"],
        ["The answer is in our documents", "Search tool (example 3)", "Answer quality depends on the search"],
        ["A tool returns huge results", "Return less: top 3 hits, first 500 characters", "The agent may need a second call"],
    ], kicker="Summary", widths=[4, 5, 4])
    d.part('Notebook 02: context as a budget, measured', 'Notebook', 'M5 - Agentic AI 1/02-models-context-tools-and-skills.ipynb', ['Read model facts and prices from the API and price one question on three models', 'Count what every call re-sends, then compact the history and count again', 'Give the agent notes that survive a fresh session', 'Measure what a skill costs when it is listed and when it is opened'], [('43,109', 'prompt tokens for five questions: every call re-sends everything before it'), ('9,465 to 2,681', 'tokens in the next prompt after compacting the history'), ('152 vs 580', 'tokens: two skills listed, and the same two opened')], 60)
    d.section('4', 'Your turn', 'Common mistakes, then give StudyBuddy a memory')
    d.two("Common mistakes with memory and knowledge", (
        "In the code", ["Pasting whole documents into the system prompt", "Search tools that return everything",
                        "Never deleting or correcting notes", "Summarising so often that facts fade"]), (
        "In the thinking", ["'The model will remember': it will not", "Trusting an answer with no source named",
                            "Storing personal data without telling the user"]),
        kicker="Watch out")
    d.exercise("Give StudyBuddy a memory and a guide", [
        "Combine the tools of examples 2 and 3 with the three StudyBuddy tools in one agent.",
        "Add two more sections to DOCS from your own course guide or module description.",
        "Session 1: tell the agent two facts about how you study.",
        "Session 2: ask a question that needs a deadline, a rule from the guide and one of your notes.",
        "Read the trace: did it read the notes, search the guide and check the date? In which order?",
    ], 30, "One answer uses all three sources, and the trace shows a read_notes, a search and a date lookup.",
        hint="TOOLS is a list: add the lists together. FUNCTIONS is a dict: merge with {**a, **b}.")
    d.close("What to remember from class 4", [
        "The context window is the desk: limited, paid for on every call",
        "Memory and knowledge are files and documents reached through tools",
        "Search, then answer, and name the source",
        "Next class: plans, structured output and keeping a human in charge",
    ])
    return d.save("M5-class-4-context-memory-knowledge.pptx")
