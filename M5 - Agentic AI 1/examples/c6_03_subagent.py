# Class 6, example 3: an agent as a tool. A manager delegates to a specialist.
from agentkit import run_agent
from studybuddy import TOOLS, FUNCTIONS, tool
from c4_03_search_tool import search_course_guide

def ask_rules_expert(question):        # a sub-agent with its own tools
    print("    [rules expert starts]")
    return run_agent(
        question,
        [tool("search_course_guide", "Search the course guide.",
              query="Keywords")],
        {"search_course_guide": search_course_guide},
        system="You answer course-rule questions from the guide only. "
               "One sentence.", show=False)

manager_tools = TOOLS + [tool(
    "ask_rules_expert",
    "Ask the specialist for grading, resit and hand-in rules.",
    question="A complete, self-contained question")]
manager_functions = {**FUNCTIONS, "ask_rules_expert": ask_rules_expert}

print("\nANSWER:", run_agent(
    "My AI mini-project will be 3 days late. How many points do I lose, "
    "and what is its due date?",
    manager_tools, manager_functions,
    system="You are StudyBuddy. Use tools for dates, and the rules expert "
           "for rules. Answer in two sentences."))
