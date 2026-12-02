# From your laptop to GitHub, the professional way.
git init && git add -A && git commit -m "Deadline Tracker v1"

# Create the repository on GitHub and push (GitHub CLI):
gh repo create deadline-tracker --private --source=. --push

# Work on a branch, never directly on main:
git switch -c feature/mark-done
#   ... build with your agent, tests pass ...
git add -A && git commit -m "Add mark-as-done"
git push -u origin feature/mark-done
gh pr create --fill                 # opens a pull request; CI runs

# After the checks are green and you have read the diff:
gh pr merge --squash --delete-branch
