"""Strategy pattern: one class per split mode.

Each strategy owns both its validation rule and its calculation, so adding a mode
means adding one class and one registry entry instead of editing two if/elif chains.
"""
from typing import Protocol

from .models import Expense


class SplitStrategy(Protocol):
    def validate(self, expense: Expense) -> None: ...

    def split(self, expense: Expense) -> dict[str, float]: ...


class EqualSplit:
    def validate(self, expense: Expense) -> None:
        if len(expense.participants) == 0:
            raise ValueError("no participants")

    def split(self, expense: Expense) -> dict[str, float]:
        part = round(expense.amount / len(expense.participants), 2)
        return {p: part for p in expense.participants}


class PercentSplit:
    def validate(self, expense: Expense) -> None:
        if sum(expense.weights.values()) != 100:
            raise ValueError("percentages must add up to 100")

    def split(self, expense: Expense) -> dict[str, float]:
        return {p: round(expense.amount * expense.weights.get(p, 0) / 100, 2)
                for p in expense.participants}


class SharesSplit:
    def validate(self, expense: Expense) -> None:
        if sum(expense.weights.values()) <= 0:
            raise ValueError("shares must be positive")

    def split(self, expense: Expense) -> dict[str, float]:
        total_shares = sum(expense.weights.values())
        return {p: round(expense.amount * expense.weights.get(p, 0) / total_shares, 2)
                for p in expense.participants}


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
