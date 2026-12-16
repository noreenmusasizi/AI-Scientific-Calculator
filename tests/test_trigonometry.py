import sympy as sp

from app.engine.trigonometry.functions import (
    sin, cos, tan,
    sec, csc, cot,
    asin, acos, atan,
    asec, acsc, acot,
    sinh, cosh, tanh,
    asinh, acosh, atanh,
)


def test_basic_trigonometry():
    assert sin(sp.pi / 6) == sp.Rational(1, 2)
    assert cos(sp.pi / 3) == sp.Rational(1, 2)
    assert tan(sp.pi / 4) == 1


def test_reciprocal_trigonometry():
    assert sec(0) == 1
    assert csc(sp.pi / 2) == 1
    assert cot(sp.pi / 4) == 1


def test_inverse_trigonometry():
    assert asin(sp.Rational(1, 2)) == sp.pi / 6
    assert acos(sp.Rational(1, 2)) == sp.pi / 3
    assert atan(1) == sp.pi / 4


def test_inverse_reciprocal_trigonometry():
    assert asec(2) == sp.pi / 3
    assert acsc(2) == sp.pi / 6
    assert acot(1) == sp.pi / 4


def test_hyperbolic_functions():
    assert sinh(0) == 0
    assert cosh(0) == 1
    assert tanh(0) == 0


def test_inverse_hyperbolic_functions():
    assert asinh(0) == 0
    assert acosh(1) == 0
    assert atanh(0) == 0
