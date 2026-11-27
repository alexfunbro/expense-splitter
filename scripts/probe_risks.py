"""Read-only probes used in Task 4 to confirm or reject candidate risks."""
import json
import tempfile
from pathlib import Path

from expense_splitter import storage
from expense_splitter.calculator import balances, split_expense
from expense_splitter.models import Expense


def main() -> None:
    e = Expense("x", 100.0, "a", ["a", "b", "c"])
    print("R1 equal split 100/3:", split_expense(e))
    b = balances([e])
    print("R1 balances:", b, "sum =", round(sum(b.values()), 2))

    pct = Expense("x", 100.0, "a", ["a", "b", "c"], mode="percent",
                  weights={"a": 0.1, "b": 64.1, "c": 35.8})
    try:
        split_expense(pct)
        print("R8 0.1+64.1+35.8 accepted")
    except ValueError as ex:
        print("R8 valid 0.1+64.1+35.8 rejected:", ex)

    odd = Expense("x", 100.0, "a", ["a", "b"], mode="percent", weights={"a": 50, "zz": 50})
    print("R11 percent weight for unknown name:", split_expense(odd))

    d = Path(tempfile.mkdtemp())
    csv_path = d / "out.csv"
    storage.export_csv([Expense('=HYPERLINK("http://evil.example","click")', 10.0, "a", ["a"])],
                       str(csv_path))
    print("R2 raw CSV:")
    print(csv_path.read_text())

    bad = d / "bad.json"
    bad.write_text('[{"description": "x", "amount": 1')
    try:
        storage.load(str(bad))
    except ValueError as ex:
        print("R4 corrupt JSON ->", type(ex).__name__, ex)

    extra = d / "extra.json"
    extra.write_text(json.dumps([{"description": "x", "amount": 1, "payer": "a",
                                  "participants": ["a"], "note": "hi"}]))
    try:
        storage.load(str(extra))
    except (TypeError, ValueError) as ex:
        print("R4b unknown key ->", type(ex).__name__, ex)


if __name__ == "__main__":
    main()
