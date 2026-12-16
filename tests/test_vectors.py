import sympy as sp
import pytest

from app.engine.vectors.functions import (
    create_vector,
    add_vectors,
    subtract_vectors,
    scalar_multiply,
    dot_product,
    cross_product,
    magnitude,
    unit_vector,
    angle_between,
    vector_components,
    normalize_vector,
)


def test_create_vector():
    assert create_vector([1, 2, 3]) == sp.Matrix([1, 2, 3])


def test_reject_invalid_vector():
    with pytest.raises(ValueError):
        create_vector([1, 2, 3, 4])


def test_add_vectors():
    assert add_vectors([1, 2], [3, 4]) == sp.Matrix([4, 6])


def test_subtract_vectors():
    assert subtract_vectors([5, 6], [2, 3]) == sp.Matrix([3, 3])


def test_scalar_multiply():
    assert scalar_multiply([1, 2, 3], 3) == sp.Matrix([3, 6, 9])


def test_dot_product():
    assert dot_product([1, 2, 3], [4, 5, 6]) == 32


def test_cross_product():
    assert cross_product([1, 0, 0], [0, 1, 0]) == sp.Matrix([0, 0, 1])


def test_magnitude():
    assert magnitude([3, 4]) == 5


def test_unit_vector():
    assert unit_vector([3, 4]) == sp.Matrix([sp.Rational(3, 5), sp.Rational(4, 5)])


def test_reject_zero_unit_vector():
    with pytest.raises(ValueError):
        unit_vector([0, 0])


def test_angle_between():
    assert angle_between([1, 0], [0, 1]) == sp.pi / 2


def test_reject_angle_with_zero_vector():
    with pytest.raises(ValueError):
        angle_between([0, 0], [1, 0])


def test_vector_components():
    assert vector_components([1, 2, 3]) == [1, 2, 3]


def test_normalize_vector():
    assert normalize_vector([0, 5]) == sp.Matrix([0, 1])
