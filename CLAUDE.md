# CLAUDE.md — Repo Conventions

## Language & Style
- Python 3.10+
- Follow PEP 8
- Use descriptive exception messages, not bare `raise`

## Branching
- Branch names: `fix/<short-description>`
- Always branch from `main`

## PR Conventions
- Title format: `fix: <what was fixed>`
- PR body must reference the issue: "Closes #<issue-number>"
- Keep PRs small and focused

## Testing
- Add or update a test in `test_calculator.py` for any logic change
- Run tests with `pytest` before opening PR

## What NOT to do
- Don't modify `README.md` unless explicitly asked
- Don't refactor unrelated code