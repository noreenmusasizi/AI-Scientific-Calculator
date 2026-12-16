import pytest

from app.engine.combinatorics import functions as comb


def test_factorial():
    assert comb.factorial(5) == 120


def test_factorial_zero():
    assert comb.factorial(0) == 1


def test_double_factorial():
    assert comb.double_factorial(7) == 105


def test_double_factorial_negative_one():
    assert comb.double_factorial(-1) == 1


def test_permutations():
    assert comb.permutations(5, 2) == 20


def test_combinations():
    assert comb.combinations(5, 2) == 10


def test_multinomial():
    assert comb.multinomial([2, 2, 1]) == 30


def test_reject_negative_factorial():
    with pytest.raises(ValueError):
        comb.factorial(-3)


def test_reject_decimal_factorial():
    with pytest.raises(ValueError):
        comb.factorial(3.5)


def test_reject_invalid_permutations():
    with pytest.raises(ValueError):
        comb.permutations(3, 5)


def test_reject_invalid_combinations():
    with pytest.raises(ValueError):
        comb.combinations(3, -1)


def test_reject_invalid_multinomial():
    with pytest.raises(ValueError):
        comb.multinomial([2, -1, 3])
