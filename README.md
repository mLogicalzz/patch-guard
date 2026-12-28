# Patch Guard

**Review smarter. Ship safer.**

An open-source Claude plugin for code reviews, bug detection, security analysis, and performance improvements. It is made of five Skills and nothing else: no server, API, database or telemetry.

## Features

- Findings with evidence, severity and confidence
- No file changes without your approval
- Says what it could not check

| Skill | Use it for |
| --- | --- |
| `code-review` | General review of correctness, error handling and readability |
| `security-review` | Injection, access control, secrets, unsafe data handling |
| `bug-hunter` | Logic errors, edge cases, runtime failures |
| `performance-review` | Complexity, repeated work, queries, leaks |
| `code-quality` | Naming, structure, duplication, documentation |

## Install

### claude.ai or Claude Desktop (ZIP)

1. Download `patch-guard-0.1.0.zip` from the [Releases page](https://github.com/mLogicalzz/patch-guard/releases). Do not use "Source code (zip)".
2. Open **Plugins** (or **Customize > Plugins**).
3. Select **Add > Upload plugin**, choose the ZIP and select **Upload**.

On Team and Enterprise plans an Owner may need to allow this.

### Claude Code (from GitHub)

Run these commands:

```
/plugin marketplace add mLogicalzz/patch-guard
/plugin install patch-guard@patch-guard
```

To try a local copy for one session: `claude --plugin-dir ./patch-guard`.

## Usage

Ask in plain words, or name a skill:

```
Review this function for bugs.
Do a security review of src/auth.py.
/patch-guard:performance-review src/report.js
```

The `patch-guard:` prefix keeps these apart from Claude Code's own review commands.

## Example report (illustrative)

Reviewed `get_user` in `db.py`. Callers were not provided.

**Finding ID:** PG-001
**Title:** SQL injection through `name`
**Severity:** High
**Confidence:** Medium
**Location:** db.py, line 2
**Evidence:** `db.execute("SELECT * FROM users WHERE name = '" + name + "'")`
**Explanation:** `name` is concatenated into the query. Whether untrusted users control it depends on the callers.
**Potential impact:** Reading or changing other rows.
**Recommended correction:** Use a parameterized query.
**Suggested patch:** `db.execute("SELECT * FROM users WHERE name = ?", (name,))`

## Severity and confidence

| Severity | Meaning |
| --- | --- |
| Critical | Substantial and immediate impact |
| High | Serious security, reliability or correctness problem |
| Medium | Meaningful, but more limited |
| Low | Minor |
| Informational | Observation, not a confirmed defect |

Confidence is separate: **High** means the code directly shows it, **Medium** means some context is missing, **Low** means it needs checking.

## Fix approval

Patch Guard reports and proposes. It asks before changing files. This is an instruction to the model, not a technical lock, so keep your own permission settings and version control.

## Supported environments

The package follows Anthropic's documented plugin format, which covers claude.ai, Claude Desktop, Cowork and Claude Code. Version 0.1.0 passes `claude plugin validate`; it has not yet been installed and exercised in each of those apps.

## Limitations

- Results come from a model and can miss problems or be wrong.
- It only sees the code and files Claude can access.
- Running tests or editing files depends on your Claude environment.
- It does not replace human review, testing or a security audit.

## Contributing, security, license

See [CONTRIBUTING.md](CONTRIBUTING.md), [SECURITY.md](SECURITY.md) and [LICENSE](LICENSE) (MIT).

Patch Guard is an independent community project. It is not affiliated with, endorsed by, or maintained by Anthropic.
