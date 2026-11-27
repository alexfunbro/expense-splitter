from .models import Expense
from .split_strategies import get_strategy


def validate_split(expense: Expense) -> None:
    get_strategy(expense.mode).validate(expense)


def split_expense(expense: Expense) -> dict[str, float]:
    strategy = get_strategy(expense.mode)
    strategy.validate(expense)
    return strategy.split(expense)


def balances(expenses):
    """Positive balance = person should receive money, negative = owes money."""
    bal = {}
    for e in expenses:
        shares = split_expense(e)
        bal[e.payer] = bal.get(e.payer, 0) + e.amount
        for person, owed in shares.items():
            bal[person] = bal.get(person, 0) - owed
    return {k: round(v, 2) for k, v in bal.items()}


def total_by_category(expenses):
    totals = {}
    for e in expenses:
        totals[e.category] = totals.get(e.category, 0) + e.amount
    return totals
