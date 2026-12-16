import sympy as sp
import pytest

from app.engine.complex_numbers.functions import (
    create_complex,
    add_complex,
    subtract_complex,
    multiply_complex,
    divide_complex,
    conjugate,
    modulus,
    argument,
    real_part,
    imaginary_part,
    complex_power,
    complex_root,
    rectangular_to_polar,
    polar_to_rectangular,
)


def test_create_complex():
    assert create_complex(3, 4) == 3 + 4 * sp.I


def test_add_complex():
    assert add_complex(2 + 3 * sp.I, 1 + 2 * sp.I) == 3 + 5 * sp.I


def test_subtract_complex():
    assert subtract_complex(5 + 4 * sp.I, 2 + sp.I) == 3 + 3 * sp.I


def test_multiply_complex():
    assert multiply_complex(2 + 3 * sp.I, 1 + 2 * sp.I) == -4 + 7 * sp.I


def test_divide_complex():
    assert sp.simplify(
        divide_complex(1 + sp.I, 1 - sp.I) - sp.I
    ) == 0


def test_divide_by_zero():
    with pytest.raises(ValueError):
        divide_complex(5 + 2 * sp.I, 0)


def test_conjugate():
    assert conjugate(3 + 4 * sp.I) == 3 - 4 * sp.I


def test_modulus():
    assert modulus(3 + 4 * sp.I) == 5


def test_argument():
    assert argument(sp.I) == sp.pi / 2


def test_zero_argument():
    with pytest.raises(ValueError):
        argument(0)


def test_real_part():
    assert real_part(3 + 4 * sp.I) == 3


def test_imaginary_part():
    assert imaginary_part(3 + 4 * sp.I) == 4


def test_complex_power():
    assert complex_power(sp.I, 2) == -1


def test_complex_root():
    assert complex_root(16, 2) == 4


def test_rectangular_to_polar():
    result = rectangular_to_polar(3 + 4 * sp.I)

    assert result["modulus"] == 5
    assert sp.simplify(result["argument"] - sp.atan(sp.Rational(4, 3))) == 0


def test_polar_to_rectangular():
    result = polar_to_rectangular(2, sp.pi / 2)

    assert sp.simplify(result - 2 * sp.I) == 0
