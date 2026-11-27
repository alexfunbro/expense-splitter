# Acceptance criteria (must stay true after every change)

| ID | Criterion | Verified by |
|----|-----------|-------------|
| AC1 | Equal, percent and shares splits give the documented results for the reference examples (pizza 30/3, taxi 60/40, rent 2:1). | `tests/test_calculator.py::test_equal_split`, `test_percent_split`, `test_shares_split` |
| AC2 | Invalid splits are rejected with `ValueError` (percentages not totalling 100, unknown mode). | `test_bad_percent_rejected`, `test_unknown_mode_rejected` |
| AC3 | Balances credit the payer with the full amount and debit each participant with their share. | `test_balances` |
| AC4 | CLI commands `add`, `balance`, `export` keep the same arguments and output format. | `tests/test_cli.py` |
| AC5 | `pytest`, `ruff check .`, `mypy expense_splitter` and `python -m build` all exit with code 0. | evidence logs |
