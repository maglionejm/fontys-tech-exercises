"""Rebuild the twelve Agentic AI decks into each module's slides/ folder:  .venv/bin/python presentations/src/agentic/build_all.py
With AGENTIC_INSTRUCTOR=1 it writes copies with speaker notes into the git-ignored instructor/ folder instead."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import decks_m5_a as a, decks_m5_b as b, decks_m5_c as c, decks_m6_a as e, decks_m6_b as f  # noqa: E401,E402
from pptx import Presentation  # noqa: E402

total = 0
for fn in (a.class_1, a.class_2, b.class_3, b.class_4, c.class_5, c.class_6,
           e.class_1, e.class_2, e.class_3, f.class_4, f.class_5, f.class_6):
    path = fn()
    n = len(Presentation(str(path)).slides)
    total += n
    print(f"{n:3} slides  {path.name}")
print(total, "slides in total")
