# Expense Splitter

Offline command-line tool for splitting shared expenses between friends or roommates.
Data is stored in a local JSON file (default `~/.expenses.json`, override with `--file`).

## Setup (Python >= 3.10)

    python -m venv .venv && source .venv/bin/activate
    pip install -r requirements.txt

## Usage

    python -m expense_splitter add "pizza" 30 ali ali,dana,timur
    python -m expense_splitter add "taxi" 50 dana ali,dana --mode percent --weights ali=60,dana=40
    python -m expense_splitter balance
    python -m expense_splitter export expenses.csv

Split modes: `equal` (default), `percent` (weights must total 100), `shares` (any positive weights).

## Checks

    python -m pytest -q
    ruff check .
    mypy expense_splitter
    python -m build --outdir /tmp/dist .

See `AGENTS.md` for rules for AI coding agents and `ACCEPTANCE_CRITERIA.md` for what must never break.
