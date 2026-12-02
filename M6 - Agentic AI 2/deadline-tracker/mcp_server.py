# mcp_server.py - gives any MCP client (Claude Code, Claude Desktop...)
# two tools that read and write YOUR deadlines.
from mcp.server.mcpserver import MCPServer
import tracker

mcp = MCPServer("deadline-tracker")


@mcp.tool()
def list_deadlines() -> str:
    """List the student's open deadlines, soonest first, with days left."""
    lines = [f"{tracker.days_left(item)} days: {item['task']} "
             f"({item['course']}), due {item['due']}"
             for item in tracker.open_items(tracker.load())]
    return "\n".join(lines) or "No open deadlines."


@mcp.tool()
def add_deadline(course: str, task: str, due: str) -> str:
    """Add a deadline. due must be YYYY-MM-DD."""
    try:
        tracker.save(tracker.add(tracker.load(), course, task, due))
        return f"Added: {task}, due {due}."
    except ValueError as problem:
        return f"Not saved: {problem}"


if __name__ == "__main__":
    mcp.run()                            # talks over stdin/stdout
