import sympy as sp

from app.engine.equations.functions import (
    solve_linear,
    solve_quadratic,
    solve_cubic,
    solve_polynomial,
    solve_simultaneous,
    numerical_solution,
)


def test_solve_linear():
    result = solve_linear("2*x + 5 = 15", "x")
    assert result == [5]


def test_solve_quadratic():
    result = solve_quadratic("x**2 - 5*x + 6 = 0", "x")
    assert result == [2, 3]


def test_solve_cubic():
    result = solve_cubic("x**3 - 6*x**2 + 11*x - 6 = 0", "x")
    assert result == [1, 2, 3]


def test_solve_polynomial():
    result = solve_polynomial("x**4 - 5*x**2 + 4 = 0", "x")
    assert result == [-2, -1, 1, 2]


def test_solve_simultaneous():
    result = solve_simultaneous(
        ["2*x + y = 7", "x - y = 2"],
        ["x", "y"],
    )

    assert result == {sp.Symbol("x"): 3, sp.Symbol("y"): 1}


def test_numerical_solution():
    result = numerical_solution("x**2 - 2 = 0", "x")

    assert abs(float(result) - 2**0.5) < 1e-10
