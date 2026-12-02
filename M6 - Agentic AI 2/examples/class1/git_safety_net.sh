# Git is the undo button for vibe coding. Five commands are enough.
git init                         # once per project: start tracking
git add -A                       # stage everything that changed
git commit -m "Working version 1: add and list"   # save a checkpoint

# ... ask the agent for a change, then look at what it did ...
git status                       # which files changed?
git diff                         # which lines changed?

# Happy?   Save a new checkpoint:
git add -A && git commit -m "Sort deadlines by date"
# Unhappy? Throw the change away and return to the checkpoint:
git restore .
