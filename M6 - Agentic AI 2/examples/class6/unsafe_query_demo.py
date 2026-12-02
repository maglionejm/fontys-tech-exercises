# unsafe_query_demo.py - why number 2 matters. Run it and read the output.
import sqlite3

db = sqlite3.connect(":memory:")
db.execute("CREATE TABLE deadlines (course TEXT, task TEXT, due TEXT)")
db.executemany("INSERT INTO deadlines VALUES (?, ?, ?)", [
    ("AI", "Agent mini-project", "2026-12-18"),
    ("Marketing", "Campaign plan", "2026-12-11"),
    ("Private", "Doctor appointment", "2026-12-09"),
])

typed = "AI' OR '1'='1"                 # typed into the "course" box

risky = f"SELECT task FROM deadlines WHERE course = '{typed}'"
print("built by gluing text:", [row[0] for row in db.execute(risky)])

safe = "SELECT task FROM deadlines WHERE course = ?"
rows = db.execute(safe, (typed,))
print("with a parameter    :", [row[0] for row in rows])
