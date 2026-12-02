# Class 5, example 3: a human approves risky actions before they happen.
from agentkit import run_agent
from studybuddy import TOOLS, FUNCTIONS, tool

RISKY = {"send_email"}

def send_email(to, text):
    return f"Email sent to {to}."            # pretend: nothing is sent

def with_approval(name, function):
    def guarded(**inputs):
        if name in RISKY:
            print(f"  ! agent wants {name}({inputs})")
            if input("  allow? (y/n) ").strip().lower() != "y":
                return "Denied by the user. Do not retry; explain instead."
        return function(**inputs)
    return guarded

tools = TOOLS + [tool("send_email", "Send an email for the student.",
                      to="Email address", text="Body of the email")]
functions = {**FUNCTIONS, "send_email": send_email}
functions = {n: with_approval(n, f) for n, f in functions.items()}

print(run_agent("Check my AI deadline and email prof@school.nl to ask "
                "for one extra week.", tools, functions))
