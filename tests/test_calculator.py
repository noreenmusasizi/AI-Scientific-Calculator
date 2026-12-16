import pytest

from app.engine.calculator import calculator


def test_calculator_sine():
    assert calculator.execute("sin", 0) == 0


def test_calculator_mean():
    assert calculator.execute("mean", [2, 4, 6, 8]) == 5.0


def test_calculator_factor():
    import sympy as sp

    x = sp.Symbol("x")

    assert calculator.execute("factor", x**2 - 9) == (
        x - 3
    ) * (x + 3)


def test_calculator_differentiation():
    import sympy as sp

    x = sp.Symbol("x")

    assert calculator.execute(
        "differentiate", x**3, x
    ) == 3 * x**2


def test_unsupported_operation():
    with pytest.raises(ValueError):
        calculator.execute("unknown_operation", 5)
