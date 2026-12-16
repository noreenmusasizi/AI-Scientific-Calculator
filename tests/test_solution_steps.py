import sympy as sp

from app.engine.solution_steps.functions import (
    explain_linear,
    explain_quadratic,
    explain_cubic,
    explain_simultaneous,
)


def test_explain_linear():
    result = explain_linear("2*x + 5 = 15", "x")

    assert result["type"] == "linear"
    assert result["answer"][sp.Symbol("x")] == 5
    assert len(result["steps"]) >= 4


def test_explain_quadratic():
    result = explain_quadratic("x**2 - 5*x + 6 = 0", "x")

    assert result["type"] == "quadratic"
    assert result["answer"][sp.Symbol("x")] == [3, 2]
    assert result["discriminant"] == 1
    assert len(result["steps"]) >= 5


def test_reject_non_linear_equation():
    try:
        explain_linear("x**2 + 2*x + 1 = 0", "x")
        assert False, "Expected ValueError"
    except ValueError:
        pass


def test_reject_non_quadratic_equation():
    try:
        explain_quadratic("2*x + 5 = 15", "x")
        assert False, "Expected ValueError"
    except ValueError:
        pass
def test_explain_cubic():
    result = explain_cubic(
        "x**3 - 6*x**2 + 11*x - 6 = 0",
        "x",
    )

    assert result["type"] == "cubic"
    assert set(result["answer"][sp.Symbol("x")]) == {1, 2, 3}
    assert result["factorised"] == (
        sp.Symbol("x") - 1
    ) * (
        sp.Symbol("x") - 2
    ) * (
        sp.Symbol("x") - 3
    )
def test_explain_simultaneous():
    result = explain_simultaneous(
        ["2*x + y = 7", "x - y = 2"],
        ["x", "y"],
    )

    assert result["type"] == "simultaneous"
    assert result["answer"] == [
        {
            sp.Symbol("x"): 3,
            sp.Symbol("y"): 1,
        }
    ]
