# Class 4, example 3: knowledge the model never saw, through a search tool.
from agentkit import run_agent
from studybuddy import tool

DOCS = {
    "grading": "The mini-project counts for 40% of the grade. The paper "
               "counts for 60%. A pass is 5.5 or higher.",
    "resit": "Students may resit one assignment per module. The resit "
             "mark is capped at 8.0.",
    "hand-in": "Hand in by email as a PDF. Late work loses one point "
               "per day.",
}

def search_course_guide(query):
    words = set(query.lower().split())
    scored = [(len(words & set(text.lower().split())), name, text)
              for name, text in DOCS.items()]
    score, name, text = max(scored)
    return f"[{name}] {text}" if score else "Nothing found."

TOOLS = [tool("search_course_guide",
              "Search the course guide. Use for any rule or grading question.",
              query="Keywords to look for")]

if __name__ == "__main__":
    print(run_agent("My resit got a 9. What mark will I receive, and why?",
                    TOOLS, {"search_course_guide": search_course_guide},
                    system="Answer only from the course guide. Name the "
                           "section you used in square brackets."))
