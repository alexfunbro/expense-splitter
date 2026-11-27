"""Strategy pattern: one class per split mode.

Each strategy owns both its validation rule and its calculation, so adding a mode
means adding one class and one registry entry instead of editing two if/elif chains.
"""
from decimal import ROUND_HALF_UP, Decimal
from typing import Protocol

from .models import Expense


def allocate_cents(amount: float, weights: list[float]) -> list[float]:
    """Split amount by weights in whole cents so the parts always sum to amount.

    Largest-remainder method: every part gets its floored cent value, then the
    leftover cents go to the largest fractional remainders (ties: list order).
    """
    total_cents = int((Decimal(str(amount)) * 100).quantize(Decimal(1), ROUND_HALF_UP))
    total_weight = sum(weights)
    if total_weight <= 0:
        raise ValueError("participants' weights must be positive")
    exact = [total_cents * w / total_weight for w in weights]
    cents = [int(x) for x in exact]
    leftover = total_cents - sum(cents)
    order = sorted(range(len(weights)), key=lambda i: (-(exact[i] - cents[i]), i))
    for i in order[:leftover]:
        cents[i] += 1
    return [c / 100 for c in cents]


class SplitStrategy(Protocol):
    def validate(self, expense: Expense) -> None: ...

    def split(self, expense: Expense) -> dict[str, float]: ...


class EqualSplit:
    def validate(self, expense: Expense) -> None:
        if len(expense.participants) == 0:
            raise ValueError("no participants")

    def split(self, expense: Expense) -> dict[str, float]:
        parts = allocate_cents(expense.amount, [1.0] * len(expense.participants))
        return dict(zip(expense.participants, parts))


class PercentSplit:
    def validate(self, expense: Expense) -> None:
        if sum(expense.weights.values()) != 100:
            raise ValueError("percentages must add up to 100")

    def split(self, expense: Expense) -> dict[str, float]:
        weights = [expense.weights.get(p, 0) for p in expense.participants]
        return dict(zip(expense.participants, allocate_cents(expense.amount, weights)))


class SharesSplit:
    def validate(self, expense: Expense) -> None:
        if sum(expense.weights.values()) <= 0:
            raise ValueError("shares must be positive")

    def split(self, expense: Expense) -> dict[str, float]:
        weights = [expense.weights.get(p, 0) for p in expense.participants]
        return dict(zip(expense.participants, allocate_cents(expense.amount, weights)))


STRATEGIES: dict[str, SplitStrategy] = {
    "equal": EqualSplit(),
    "percent": PercentSplit(),
    "shares": SharesSplit(),
}


def get_strategy(mode: str) -> SplitStrategy:
    try:
        return STRATEGIES[mode]
    except KeyError:
        raise ValueError("unknown mode " + mode) from None
