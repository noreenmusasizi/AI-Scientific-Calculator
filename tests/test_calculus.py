import sympy as sp

from app.engine.calculus.functions import (
    differentiate,
    integrate,
    definite_integral,
    calculate_limit,
    partial_derivative,
    second_derivative,
)

x, y = sp.symbols("x y")


def test_differentiate():
    assert differentiate(x**3, x) == 3 * x**2


def test_integrate():
    assert integrate(2 * x, x) == x**2


def test_definite_integral():
    assert definite_integral(x, x, 0, 2) == 2


def test_calculate_limit():
    assert calculate_limit(
        (x**2 - 1) / (x - 1), x, 1
    ) == 2


def test_partial_derivative():
    assert partial_derivative(x**2 + y**2, x) == 2 * x


def test_second_derivative():
    assert second_derivative(x**3, x) == 6 * x
