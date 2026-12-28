# Contributing

1. Open an issue describing the problem or the change.
2. Fork, branch, and keep the pull request to one topic.
3. Run `python3 tests/check.py` and `claude plugin validate . --strict`.
4. For skill changes, run the matching cases in `tests/scenarios.md` in a fresh Claude session and put the results in the pull request.

## Skills

- One folder per skill: `skills/<kebab-case-name>/SKILL.md`, with `name` matching the folder and a `description` that says what it does and when to use it.
- Each skill is self-contained, so the text from `## Review method` to the end is repeated in all five. Change it in all five; the check fails if they differ.
- Skills only: no servers, external services or dependencies.

## Documentation and pull requests

Use plain language, claim only what you verified, update README and CHANGELOG with behavior changes, and never include real credentials or private code.
