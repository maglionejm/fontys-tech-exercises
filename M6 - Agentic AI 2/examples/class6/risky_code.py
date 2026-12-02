# risky_code.py - three things coding agents sometimes write. Spot them.
import os
import anthropic

client = anthropic.Anthropic(api_key="aaaa-bbbb-cccc-dddd")           # 1


def find_deadlines(db, course):
    query = f"SELECT task, due FROM deadlines WHERE course = '{course}'"  # 2
    return db.execute(query).fetchall()


def export(filename):
    os.system(f"cp deadlines.json {filename}")                        # 3
