Before I commit, review the changes in `git diff` as a security reviewer.

Check specifically for:
- secrets or keys written in code, or in files missing from .gitignore
- user input that reaches a shell command, a file path or a database query
- packages that were added: are they real, well known, and needed?
- tests that were deleted or weakened to make them pass

For each finding give the file, the line, why it matters in one
sentence, and the smallest fix. If you find nothing, say what you checked.
