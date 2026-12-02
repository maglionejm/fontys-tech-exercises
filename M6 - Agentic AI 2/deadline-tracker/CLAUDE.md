# Deadline Tracker

A small study tool. Read SPEC.md before changing behaviour.

## Commands
- Run the tests: `pytest -q`
- Run the CLI: `python cli.py list`
- Run the web app: `streamlit run app.py`

## Rules
- Logic lives in tracker.py and never prints. cli.py and app.py only
  call tracker.py.
- Dates are always YYYY-MM-DD strings.
- Every new function gets a test in tests/ before it is used.
- Small steps: one feature per change, run the tests after each.
- Never read or print .env. Never commit deadlines.json.

## Style
- Standard library first. Ask before adding a package.
- Short functions, clear names, no clever one-liners.
