import pytest

from expense_splitter.calculator import balances, split_expense, total_by_category
from expense_splitter.models import Expense


def test_equal_split():
    e = Expense("pizza", 30.0, "ali", ["ali", "dana", "timur"])
    assert split_expense(e) == {"ali": 10.0, "dana": 10.0, "timur": 10.0}


def test_percent_split():
    e = Expense("taxi", 50.0, "dana", ["ali", "dana"], mode="percent",
                weights={"ali": 60, "dana": 40})
    assert split_expense(e) == {"ali": 30.0, "dana": 20.0}


def test_shares_split():
    e = Expense("rent", 90.0, "ali", ["ali", "dana"], mode="shares",
                weights={"ali": 2, "dana": 1})
    assert split_expense(e) == {"ali": 60.0, "dana": 30.0}


def test_bad_percent_rejected():
    e = Expense("x", 10.0, "a", ["a", "b"], mode="percent", weights={"a": 50, "b": 40})
    with pytest.raises(ValueError):
        split_expense(e)


def test_balances():
    e = Expense("pizza", 30.0, "ali", ["ali", "dana", "timur"])
    assert balances([e]) == {"ali": 20.0, "dana": -10.0, "timur": -10.0}


def test_total_by_category():
    es = [Expense("a", 10.0, "x", ["x"], category="food"),
          Expense("b", 5.0, "x", ["x"], category="food")]
    assert total_by_category(es) == {"food": 15.0}


def test_unknown_mode_rejected():
    e = Expense("x", 10.0, "a", ["a"], mode="random")
    with pytest.raises(ValueError):
        split_expense(e)
