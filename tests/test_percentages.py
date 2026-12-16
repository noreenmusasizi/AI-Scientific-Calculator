import pytest

from app.engine.percentages.functions import (
    calculate_percentage,
    find_percentage,
    percentage_increase,
    percentage_decrease,
    reverse_percentage,
)


def test_calculate_percentage():
    assert calculate_percentage(200, 15) == 30


def test_find_percentage():
    assert find_percentage(25, 100) == 25


def test_percentage_increase():
    assert percentage_increase(200, 10) == 220


def test_percentage_decrease():
    assert percentage_decrease(200, 10) == 180


def test_reverse_percentage():
    assert reverse_percentage(220, 10) == pytest.approx(200)


def test_find_percentage_zero_whole():
    with pytest.raises(ZeroDivisionError):
        find_percentage(25, 0)


def test_reverse_percentage_invalid():
    with pytest.raises(ZeroDivisionError):
        reverse_percentage(100, -100)
