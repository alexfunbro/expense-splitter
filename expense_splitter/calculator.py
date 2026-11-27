from .models import Expense


def validate_split(expense: Expense):
    if expense.mode == "equal":
        if len(expense.participants) == 0:
            raise ValueError("no participants")
    elif expense.mode == "percent":
        if sum(expense.weights.values()) != 100:
            raise ValueError("percentages must add up to 100")
    elif expense.mode == "shares":
        if sum(expense.weights.values()) <= 0:
            raise ValueError("shares must be positive")
    else:
        raise ValueError("unknown mode " + expense.mode)


def split_expense(expense: Expense):
    validate_split(expense)
    result = {}
    if expense.mode == "equal":
        part = round(expense.amount / len(expense.participants), 2)
        for p in expense.participants:
            result[p] = part
    elif expense.mode == "percent":
        for p in expense.participants:
            result[p] = round(expense.amount * expense.weights.get(p, 0) / 100, 2)
    elif expense.mode == "shares":
        total_shares = sum(expense.weights.values())
        for p in expense.participants:
            result[p] = round(expense.amount * expense.weights.get(p, 0) / total_shares, 2)
    return result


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
