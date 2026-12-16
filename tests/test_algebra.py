import sympy as sp

from app.engine.algebra.functions import (
    simplify_expression,
    expand_expression,
    factor_expression,
    solve_equation,
    differentiate_expression,
    integrate_expression,
)


x = sp.Symbol("x")


def test_simplify_expression():
    assert simplify_expression(x + x) == 2 * x


def test_expand_expression():
    assert expand_expression((x + 2) ** 2) == x**2 + 4*x + 4


def test_factor_expression():
    assert factor_expression(x**2 - 9) == (x - 3) * (x + 3)


def test_solve_equation():
    assert solve_equation(x**2 - 4, x) == [-2, 2]


def test_differentiate_expression():
    assert differentiate_expression(x**3, x) == 3 * x**2


def test_integrate_expression():
    assert integrate_expression(2 * x, x) == x**2
