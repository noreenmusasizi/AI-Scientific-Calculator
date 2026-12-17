import sympy as sp
import pytest

from app.engine.parser import parse_expression


def test_power():
    assert parse_expression("2^3") == 8


def test_square_root():
    assert parse_expression("sqrt(144)") == 12


def test_trigonometry():
    assert parse_expression("sin(pi/2)") == 1


def test_implicit_multiplication():
    x = sp.Symbol("x")
    assert parse_expression("2x + 5") == 2 * x + 5


def test_factorial():
    assert parse_expression("factorial(5)") == 120


def test_empty_expression():
    with pytest.raises(ValueError):
        parse_expression("")


def test_invalid_expression():
    with pytest.raises(ValueError):
        parse_expression("2 +")


def test_memory_variable_substitution():
    assert parse_expression(
        "A + B",
        variables={"A": 25, "B": 5}
    ) == 30


def test_memory_variable_multiplication():
    assert parse_expression(
        "A * B",
        variables={"A": 25, "B": 5}
    ) == 125


def test_memory_variable_powers():
    assert parse_expression(
        "A^2 + B^2",
        variables={"A": 25, "B": 5}
    ) == 650


def test_undefined_variable():
    with pytest.raises(ValueError):
        parse_expression("A + B", variables={"A": 25})
