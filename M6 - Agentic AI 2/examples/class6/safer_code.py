# safer_code.py - the same three things, done safely.
import shutil
from pathlib import Path
import anthropic
from dotenv import load_dotenv

load_dotenv()
client = anthropic.Anthropic()          # 1 key comes from .env, not code


def find_deadlines(db, course):
    query = "SELECT task, due FROM deadlines WHERE course = ?"
    return db.execute(query, (course,)).fetchall()     # 2 a parameter


def export(filename):
    target = Path("exports") / Path(filename).name     # 3 no shell, and
    target.parent.mkdir(exist_ok=True)                 #   only our folder
    shutil.copy("deadlines.json", target)
