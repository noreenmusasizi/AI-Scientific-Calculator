import pytest
import sympy as sp

from app.engine.fractions.functions import (
    simplify_fraction,
    add_fractions,
    subtract_fractions,
    multiply_fractions,
    divide_fractions,
    fraction_to_decimal,
    decimal_to_fraction,
    improper_to_mixed,
    mixed_to_improper,
)


def test_simplify_fraction():
    assert simplify_fraction(6, 8) == sp.Rational(3, 4)


def test_add_fractions():
    assert add_fractions("1/2", "1/3") == sp.Rational(5, 6)


def test_subtract_fractions():
    assert subtract_fractions("3/4", "1/2") == sp.Rational(1, 4)


def test_multiply_fractions():
    assert multiply_fractions("2/3", "3/4") == sp.Rational(1, 2)


def test_divide_fractions():
    assert divide_fractions("1/2", "3/4") == sp.Rational(2, 3)


def test_zero_denominator():
    with pytest.raises(ZeroDivisionError):
        simplify_fraction(1, 0)


def test_division_by_zero():
    with pytest.raises(ZeroDivisionError):
        divide_fractions("1/2", "0")


def test_fraction_to_decimal():
    assert fraction_to_decimal("3/4") == sp.Float("0.75")


def test_decimal_to_fraction():
    assert decimal_to_fraction("0.75") == sp.Rational(3, 4)


def test_improper_to_mixed():
    assert improper_to_mixed("7/3") == (2, sp.Rational(1, 3))


def test_mixed_to_improper():
    assert mixed_to_improper(2, 1, 3) == sp.Rational(7, 3)
