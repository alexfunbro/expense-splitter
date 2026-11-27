"""Regression tests for the two mitigated risks (R1 rounding, R2 CSV injection)."""
import csv

import pytest

from expense_splitter.calculator import balances, split_expense
from expense_splitter.models import Expense
from expense_splitter.storage import export_csv


@pytest.mark.parametrize("expense", [
    Expense("x", 100.0, "a", ["a", "b", "c"]),
    Expense("x", 10.0, "a", ["a", "b", "c"]),
    Expense("x", 0.05, "a", ["a", "b"]),
    Expense("x", 100.0, "a", ["a", "b", "c"], mode="shares", weights={"a": 1, "b": 1, "c": 1}),
    Expense("x", 99.99, "a", ["a", "b", "c"], mode="percent",
            weights={"a": 33.3, "b": 33.3, "c": 33.4}),
])
def test_r1_shares_sum_to_amount(expense):
    shares = split_expense(expense)
    assert round(sum(shares.values()), 2) == expense.amount


def test_r1_remainder_goes_to_first_participants_deterministically():
    assert split_expense(Expense("x", 100.0, "a", ["a", "b", "c"])) == \
        {"a": 33.34, "b": 33.33, "c": 33.33}


def test_r1_balances_net_to_zero():
    b = balances([Expense("x", 100.0, "b", ["a", "b", "c"])])
    assert round(sum(b.values()), 2) == 0


@pytest.mark.parametrize("dangerous", ["=1+1", "+cmd", "-2+3", "@SUM(A1)", "\t=1", "\r=1"])
def test_r2_formula_like_text_is_neutralised(tmp_path, dangerous):
    path = tmp_path / "out.csv"
    export_csv([Expense(dangerous, 10.0, dangerous, [dangerous], category=dangerous)], str(path))
    with open(path, newline="") as f:
        row = list(csv.reader(f))[1]
    for cell in (row[0], row[2], row[3]):
        assert cell == "'" + dangerous


def test_r2_normal_text_unchanged(tmp_path):
    path = tmp_path / "out.csv"
    export_csv([Expense("pizza", 30.0, "ali", ["ali"], category="food")], str(path))
    assert path.read_text().splitlines()[1] == "pizza,30.0,ali,food"


def test_r1_zero_participant_weights_rejected_not_crash():
    # Found while reviewing the AI-proposed diff: ZeroDivisionError before this guard.
    e = Expense("x", 100.0, "a", ["a", "b"], mode="percent", weights={"zz": 100})
    with pytest.raises(ValueError):
        split_expense(e)
