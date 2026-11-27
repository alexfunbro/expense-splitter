import csv
import json
import os

from .models import Expense

DEFAULT_FILE = os.path.expanduser("~/.expenses.json")


def load(path=DEFAULT_FILE):
    if not os.path.exists(path):
        return []
    with open(path) as f:
        data = json.load(f)
    return [Expense(**item) for item in data]


def save(expenses, path=DEFAULT_FILE):
    with open(path, "w") as f:
        json.dump([e.__dict__ for e in expenses], f, indent=2)


FORMULA_PREFIXES = ("=", "+", "-", "@", "\t", "\r")


def csv_safe(value: str) -> str:
    """Neutralise spreadsheet formula injection (OWASP CSV injection guidance)."""
    text = str(value)
    return "'" + text if text.startswith(FORMULA_PREFIXES) else text


def export_csv(expenses, path):
    with open(path, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["description", "amount", "payer", "category"])
        for e in expenses:
            w.writerow([csv_safe(e.description), e.amount, csv_safe(e.payer), csv_safe(e.category)])
