"""Module 5 - Agentic AI 1, classes 1 and 2."""
from deckkit import Deck

M = "M5 - Agentic AI 1"
COURSE = "Agentic AI 1 - Module 5"
E = "examples/"


def class_1():
    d = Deck(M, COURSE, "M5 Class 1 - From chatbot to agent")
    d.title("Module 5 - Class 1 of 6", "From chatbot to agent",
            "What a language model can do alone, what it cannot, and the one idea that turns it into an agent")
    d.bullets("After today you can do four things", [
        "Call a language model from Python and read what comes back",
        "Give the model a role with a system prompt",
        "Explain why the model forgets everything, and keep a conversation going anyway",
        "Name the three things a model alone cannot do, which is why agents exist",
    ], kicker="Today", note="You need: Python 3.11+, the anthropic package, and an API key in your environment.")
    d.table("Six classes, one running example: StudyBuddy, a study assistant", ["Class", "Topic", "What StudyBuddy gains"], [
        ["1", "From chatbot to agent", "A voice: it can answer, with a role"],
        ["2", "Tools", "Hands: it can look up deadlines and dates"],
        ["3", "The agent loop", "Persistence: it works in steps until done"],
        ["4", "Context, memory, knowledge", "A memory and a course guide to search"],
        ["5", "Plans, structure, guardrails", "A plan, clean data, and a human in charge"],
        ["6", "Evals and teams of agents", "A scorecard and a colleague"],
    ], kicker="The module", widths=[1, 4, 6])
    d.section("1", "What is an agent?", "Theory: three words you will use all module")
    d.cards('An agent has three parts', [('1', 'A model', 'The language model reads the situation and decides what to do next. It supplies judgement.'), ('2', 'Tools', 'Functions the model can ask for: look up, calculate, save, send. They supply facts and actions.'), ('3', 'A loop', 'Code that keeps calling the model and running tools until the goal is reached or a limit stops it.')], kicker='The idea', note="Google's 2024 whitepaper names the same three: the model, the tools and the orchestration layer.")
    d.two("A chatbot answers. An agent acts.", (
        "Chatbot", ["You ask, it writes text, it stops", "Knows only what it learned in training and what you typed",
                    "Cannot check anything in the world", "Example: 'Write me a study plan'"]), (
        "Agent", ["You give a goal, it takes steps until the goal is reached", "Can use tools: look things up, calculate, save, send",
                  "Decides the next step itself, based on what the last step returned", "Example: 'Find my next deadline and plan around it'"]),
        kicker="The idea", note="Same language model inside. The difference is everything built around it.")
    d.quote("An LLM agent runs tools in a loop to achieve a goal.", "Simon Willison, 2025. The shortest useful definition, and the one this module follows.")
    d.flow("An agent is a model, tools and a loop", [
        ("Goal", "What the user wants, in plain language"),
        ("Model", "Reads everything so far and decides: answer, or use a tool?"),
        ("Tool", "Our code runs: search, calculate, read a file"),
        ("Result", "What the tool returned goes back to the model"),
        ("Answer", "The model decides it has enough and replies"),
    ], kicker="The idea", loop=(3, 1, "repeat until the model has what it needs"), below=[
        "Class 1 builds the Model box. Class 2 adds Tool and Result. Class 3 closes the loop.",
        "In plain words: a student who may open the book, use a calculator and check the calendar before answering.",
    ])
    d.table("Workflow or agent: who decides the next step?", ["", "Workflow", "Agent"], [
        ["Who chooses the steps", "The programmer, in advance", "The model, while it runs"],
        ["Good for", "Tasks that are the same every time", "Tasks where the path depends on what is found"],
        ["Cost and speed", "Predictable", "Varies: more steps, more tokens"],
        ["Example", "Translate every new email to English", "Answer a student's question using whatever sources are needed"],
    ], kicker="The idea", widths=[3, 5, 5],
        note="Source: Anthropic, 'Building effective agents' (2024). Their advice: use the simplest thing that works.")
    d.sources('Five organisations, one definition of an agent', [('Anthropic', 'Building effective agents', '2024', 'Separates workflows (steps fixed in code) from agents (the model directs its own steps). Start with the simplest design.'), ('OpenAI', 'A practical guide to building agents', '2025', 'An agent is a model, tools and instructions, working inside guardrails. Use one when rules-based automation falls short.'), ('Google', 'Agents (whitepaper)', '2024', 'Model, tools and an orchestration layer that cycles through reasoning and acting until the goal is met.'), ('AWS', 'Agentic AI patterns and workflows on AWS', '2025', 'A catalogue of reusable patterns, from prompt chaining and routing to multi-agent collaboration.'), ('Microsoft', 'AI Agents for Beginners', '2025', 'A free lesson-by-lesson course that covers the same building blocks with code samples.')])
    d.section("2", "Talking to a model from Python", "Practice: four small programs")
    d.bullets("Setup: one package and one key", [
        ("Install the package", ["pip install anthropic"]),
        ("Get an API key from the Claude Console and put it in your environment", [
            "macOS / Linux:  export ANTHROPIC_API_KEY=...        Windows:  setx ANTHROPIC_API_KEY ...",
            "The code never contains the key. anthropic.Anthropic() finds it by itself."]),
        ("Every call costs a little money, counted in tokens", ["A token is a piece of a word. 'deadline' is one or two tokens.",
                                                              "We use the small, cheap model in class: claude-haiku-5-5."]),
    ], kicker="Before we code", note="Treat the key like a password: never in code, never in a screenshot, never on GitHub.")
    d.code("Example 1: your first call", E + "c1_01_first_call.py", kicker="Code", notes=[
        "messages is a list. Each message has a role (user or assistant) and content.",
        "max_tokens is a ceiling for the answer, not a target.",
        "The reply is a list of blocks. Today all blocks are text. In class 2 a new kind appears.",
        "usage tells you what you paid for.",
    ], output=d.out("c1_01_first_call.txt", width=58))
    d.two("Tokens: what goes in, what comes out, what you pay", (
        "Input tokens", ["Everything you send: system prompt, all messages, tool descriptions", "Counted again on every call",
                         "Example 1 sent 24"]), (
        "Output tokens", ["Everything the model writes", "Cost more per token than input", "Example 1 received about 40"]),
        kicker="Concept", note="In plain words: you pay for reading and for writing, and writing is the expensive part.")
    d.code("Example 2: the system prompt gives the model a role", E + "c1_02_system_prompt.py", kicker="Code", notes=[
        "Same question, two system prompts, two different answers.",
        "The system prompt is where you say who the model is, how to answer and what never to do.",
        "The user message is the task. Keep the two apart.",
    ], output=d.out("c1_02_system_prompt.txt", max_lines=9, width=58))
    d.code("Example 3: the model remembers nothing", E + "c1_03_memory.py", kicker="Code", notes=[
        "Each call starts from zero. The model has no memory between calls.",
        "A 'conversation' is our own list. We add every message and send the whole list each time.",
        "This is why long chats get slower and cost more: the list keeps growing. Class 4 deals with that.",
    ], output=d.out("c1_03_memory.txt", width=58))
    d.code("Example 4: three things a model alone cannot do", E + "c1_04_limits.py", kicker="Code", notes=[
        "No clock: it does not know today's date.",
        "No private data: it has never seen your timetable.",
        "No hands: it can write an email, it cannot send one.",
        "Good models say so. Weaker ones guess, which is worse.",
    ], output=d.out("c1_04_limits.txt", max_lines=12, width=58))
    d.table("Every limit has the same cure: give the model a tool", ["Limit", "What the model says", "The tool that fixes it (class 2)"], [
        ["No clock", "'I can't know today's date'", "get_today()"],
        ["No private data", "'I don't have access to your schedule'", "get_deadlines(course)"],
        ["No hands", "'I can't send emails'", "send_email(to, text), with your approval"],
    ], kicker="Bridge to class 2", widths=[3, 5, 5],
        note="This is the whole reason agents exist: the model supplies judgement, the tools supply facts and actions.")
    d.two("Common mistakes in week one", (
        "In the code", ["Reading reply.content[0].text without checking the block type", "Forgetting to append the assistant's reply to the history",
                        "Setting max_tokens so low that the answer is cut (stop_reason says max_tokens)"]), (
        "In the thinking", ["Believing the model 'knows' you from an earlier call", "Putting the task in the system prompt and the role in the user message",
                            "Pasting the API key into the code 'just for now'"]),
        kicker="Watch out")
    d.exercise("Build a study coach you can talk to", [
        "Copy c1_03_memory.py to my_coach.py.",
        "Add a system prompt: a study coach for your own programme, with two rules of your choice.",
        "Wrap the call in a loop: read a question with input(), add it to the history, print the answer, add the answer to the history.",
        "Ask three questions where the third depends on the first. Check that it remembers.",
        "Print the input tokens of every call. What happens to the number?",
    ], 25, "Your coach answers in its role, remembers the first question at the third, and you can explain why the token count rises.",
        hint="The loop needs exactly two appends per turn: one for the user, one for the assistant.")
    d.close("What to remember from class 1", [
        "An agent is a model that uses tools in a loop to reach a goal",
        "A call is: system prompt + list of messages in, list of blocks + usage out",
        "The model has no memory: the conversation is a list that we keep and resend",
        "No clock, no private data, no hands. Next class: tools",
    ])
    return d.save("M5-class-1-from-chatbot-to-agent.pptx")


def class_2():
    d = Deck(M, COURSE, "M5 Class 2 - Tools")
    d.title("Module 5 - Class 2 of 6", "Tools: giving the model hands",
            "How a model asks for a function, how our code runs it, and how the result gets back")
    d.bullets("After today you can do four things", [
        "Describe a Python function so that a model can ask for it",
        "Read a tool request, run the function yourself and send the result back",
        "Offer several tools and let the model choose",
        "Write tool descriptions that the model uses correctly",
    ], kicker="Today", note="Last class: a model alone has no clock, no private data and no hands.")
    d.section("1", "How tool use works", "Theory: the model never runs anything")
    d.cards('Three facts about tools', [('1', 'The model asks', 'A tool request is text in a fixed format: a name and inputs. The model never executes anything.'), ('2', 'Our code runs', 'We decide whether to run the function, run it, and turn the result into text.'), ('3', 'The description steers', 'The model chooses and fills in tools from their descriptions alone. Vague description, wrong call.')], kicker='The mechanism', note=None)
    d.flow("A tool call is a conversation in four messages", [
        ("1. We ask", "Question + the list of tools we offer"),
        ("2. Model requests", "'Please run get_deadlines with course = AI'"),
        ("3. We run it", "Our Python function executes; we send back what it returned"),
        ("4. Model answers", "It writes the final answer using the result"),
    ], kicker="The mechanism", below=[
        "The model only writes text. A tool request is text in a fixed format that our code can read.",
        "Our code decides whether to run it. That is where safety lives (class 5).",
        "In plain words: the model is a manager who can only write notes. We are the staff who carry them out.",
    ])
    d.two("A tool is a function plus a description", (
        "The function (Python)", ["Ordinary code: look up, calculate, save, send", "Takes named inputs, returns something we turn into text",
                                  "The model never sees this code"]), (
        "The description (JSON)", ["name: what to call it", "description: what it does and when to use it",
                                   "input_schema: which inputs, of which type, which are required", "This is all the model sees"]),
        kicker="The mechanism", note="The description is a small prompt. If it is vague, the model uses the tool badly.")
    d.table("stop_reason tells you what the model wants next", ["stop_reason", "Meaning", "What our code does"], [
        ["end_turn", "The model finished its answer", "Show the text to the user"],
        ["tool_use", "The model wants one or more tools run", "Run them, send the results, call again"],
        ["max_tokens", "The answer hit the ceiling and was cut", "Raise max_tokens or ask for a shorter answer"],
    ], kicker="The mechanism", widths=[2, 5, 5], note="Class 3 turns this table into a loop.")
    d.sources('Every platform has the same mechanism under a different name', [('Anthropic', 'Writing effective tools for agents', '2025', 'Design tools for agents, not for programmers: clear names, meaningful results, answers that do not waste tokens.'), ('OpenAI', 'Function calling guide', '2023 onwards', 'The model returns a function name and JSON arguments that follow your schema; your application executes it.'), ('Google', 'Agents (whitepaper)', '2024', 'Three kinds of tool: extensions, functions and data stores. Functions run on the client side, as in this class.'), ('AWS', 'Amazon Bedrock AgentCore Gateway', '2025', 'Turns existing APIs and Lambda functions into tools an agent can call, including over MCP.'), ('Microsoft', 'Semantic Kernel: plugins', '2023 onwards', 'Functions with descriptions are registered as plugins, and the model picks which to call.')])
    d.section("2", "Tools in code", "Practice: four small programs")
    d.code("Example 1: describe a tool and watch the model ask for it", E + "c2_01_tool_schema.py", kicker="Code", notes=[
        "We pass tools=[...] with the call.",
        "The model did not answer. It stopped with tool_use.",
        "The reply has a new kind of block: tool_use, with a name and an input.",
        "The model turned 'my AI course' into course = 'AI' by reading our description.",
    ], output=d.out("c2_01_tool_schema.txt"))
    d.code("Example 2: run the tool and send the result back", E + "c2_02_tool_roundtrip.py", kicker="Code", notes=[
        "get_deadlines(**request.input) is the moment our code runs.",
        "We append two messages: the model's request, then our tool_result.",
        "tool_use_id links the result to the request.",
        "The second call returns normal text. The model now knows the deadline.",
    ], output=d.out("c2_02_tool_roundtrip.txt", width=58))
    d.bullets("What the message list looks like after one tool call", [
        ("user", ["'What is due in my AI course?'"]),
        ("assistant", ["tool_use: get_deadlines, input {'course': 'AI'}, id 'toolu_01...'"]),
        ("user", ["tool_result for id 'toolu_01...': 'Paper on generative AI, due Friday 23:59'"]),
        ("assistant", ["'Your AI course has one open deadline: a paper on generative AI, due Friday at 23:59.'"]),
    ], kicker="Concept", note="Tool results travel in a user message, because they come from our side of the conversation.")
    d.code("Example 3: several tools, the model chooses", E + "c2_03_two_tools.py", kicker="Code", notes=[
        "tool() is a helper that writes the schema for us. We reuse it all module.",
        "FUNCTIONS maps each tool name to the code that runs it.",
        "The model picks the right tool per question, and picks none for 'Say hello'.",
        "It chooses from the descriptions alone.",
    ], output=d.out("c2_03_two_tools.txt", width=62))
    d.code("Example 4: typed inputs and exact results", E + "c2_04_calculator.py", kicker="Code", notes=[
        "The schema says a and b are numbers, so the model sends 48217, not '48,217'.",
        "Models are good at arithmetic, not guaranteed. A function is guaranteed.",
        "Rule of thumb: if code can do it exactly, make it a tool.",
    ], output=d.out("c2_04_calculator.txt", width=58))
    d.table("Good tool descriptions answer three questions", ["Question", "Weak", "Better"], [
        ["What does it do?", "'Gets data'", "'Return the student's open deadlines for one course'"],
        ["When should it be used?", "(nothing)", "'Use for any question about what is due or when'"],
        ["What do the inputs look like?", "course: string", "course: 'Course name, e.g. AI or Marketing'"],
    ], kicker="Craft", widths=[3, 3, 6],
        note="Test your description on a classmate: could they call the function correctly from the text alone?")
    d.two("Design rules for tools", (
        "Do", ["One clear job per tool", "Return text the model can read: short, labelled, with units",
               "Return a helpful message when nothing is found", "Give examples of valid inputs in the description"]), (
        "Avoid", ["Tools that overlap ('get_info' and 'get_data')", "Returning a 5,000-line dump: it fills the context",
                  "Hidden side effects: a 'read' tool that also writes", "More tools than the task needs"]),
        kicker="Craft", note="Fewer, clearer tools beat many overlapping ones. The model has to read every description on every call.")
    d.two("Common mistakes with tools", (
        "In the code", ["Forgetting to append the assistant message before the tool_result", "Sending tool_result with the wrong tool_use_id",
                        "Not passing tools= again on the second call", "Returning a Python object instead of text"]), (
        "In the thinking", ["Assuming the model ran the function. It never does.", "Blaming the model when the description was vague",
                            "Giving a tool power it does not need (delete, send, pay)"]),
        kicker="Watch out")
    d.exercise("Give StudyBuddy a timetable", [
        "Start from c2_03_two_tools.py.",
        "Write a function get_timetable(day) that returns your real lessons for a weekday from a dictionary.",
        "Describe it with tool(...): what it does, when to use it, what 'day' looks like.",
        "Add it to TOOLS and FUNCTIONS. Ask: 'Do I have class on Thursday?' and print which tool the model asked for.",
        "Complete the round trip as in example 2 so the model answers in a sentence.",
        "Now make the description vague ('Gets stuff') and ask again. What changes?",
    ], 30, "The model calls get_timetable with a sensible day, answers from your data, and you have seen a vague description fail or confuse it.",
        hint="Step 5 needs two appended messages and a second call with the same tools.")
    d.close("What to remember from class 2", [
        "The model requests a tool; our code runs it. Always.",
        "A tool is a function plus a description, and the description is a prompt",
        "stop_reason tool_use means: run the tools, send tool_result, call again",
        "Next class: put that in a loop, and the agent can take as many steps as it needs",
    ])
    return d.save("M5-class-2-tools.pptx")
