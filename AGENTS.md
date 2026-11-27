# AGENTS.md — Expense Splitter

Instructions for AI coding agents (Claude, Codex, Copilot, etc.) working in this repository.
Humans review every change; these rules are binding for agents.

## Purpose
Small offline Python CLI that records shared expenses in a local JSON file, splits each
expense between participants (equal / percent / shares) and prints who owes whom.
No network access, no server, no real user data.

## Architecture
| Path | Responsibility |
|------|----------------|
| `expense_splitter/models.py` | `Expense` dataclass (data only, no logic) |
| `expense_splitter/calculator.py` | Pure business logic: validation, splitting, balances, totals |
| `expense_splitter/split_strategies.py` | One class per split mode (Strategy pattern, added in Task 3) |
| `expense_splitter/storage.py` | JSON load/save and CSV export (only module that touches files) |
| `expense_splitter/cli.py` | argparse entry point; parsing + printing only, no calculations |
| `tests/` | pytest suite; `test_cli.py` holds CLI characterization tests |

Keep the layering: `cli -> calculator/storage -> models`. Calculator must stay free of I/O.

## Setup (Python >= 3.10)
```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
```

## Safe commands (agents may run these without asking)
```bash
python -m pytest -q          # full test suite, must stay green
ruff check .                 # lint
mypy expense_splitter        # type check
python -m build --outdir /tmp/dist .   # packaging check, output outside repo
python -m expense_splitter --file /tmp/agent-test.json balance   # manual run, temp file only
git status / git diff / git log
```

## Coding conventions
- PEP 8, enforced by `ruff`; type hints on all new or changed functions.
- Money: never compare floats with `==`; amounts must be rounded to cents and shares must sum to the expense amount.
- Raise `ValueError` with a clear message for invalid input; the CLI turns it into an error message and exit code 2.
- Small, focused diffs. One logical change per commit, message in imperative mood.

## Test expectations
- Every behaviour change or bug fix comes with a test that fails before and passes after.
- Do not delete, skip or weaken existing tests to make a change pass.
- Report the exact commands you ran and the real pass/fail counts. Never claim a test ran if it did not.

## Forbidden actions
- Do NOT read, create or commit secrets, tokens, `.env` files or real personal/financial data.
- Do NOT touch the user's real data file `~/.expenses.json`; use temp files under `/tmp` for manual runs.
- Do NOT deploy, publish to PyPI, push to `main`, force-push or rewrite git history.
- Do NOT run destructive commands (`rm -rf`, `git reset --hard`, `git clean -fdx`) outside `/tmp`.
- Do NOT add, remove or upgrade dependencies (`requirements.txt`, `pyproject.toml`) without explicit human approval in the task.
- Do NOT add network calls, telemetry or new file locations.

## Review gates
1. Agent works on a feature branch, never on `main`.
2. Before handing over: pytest, ruff, mypy and build all pass; output is attached.
3. A human reads the full diff and approves before merge.
