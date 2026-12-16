import pytest
import sympy as sp

from app.engine.powers.functions import (
    calculate_power,
    square,
    cube,
    square_root,
    cube_root,
    nth_root,
    natural_log,
    common_log,
    logarithm,
)


def test_calculate_power():
    assert calculate_power(2, 3) == 8


def test_square():
    assert square(5) == 25


def test_cube():
    assert cube(3) == 27


def test_square_root():
    assert square_root(144) == 12


def test_cube_root():
    assert cube_root(27) == 3


def test_nth_root():
    assert nth_root(81, 4) == 3


def test_nth_root_negative_number():
    assert nth_root(-27, 3) == -3


def test_nth_root_zero_degree():
    with pytest.raises(ValueError):
        nth_root(16, 0)


def test_natural_log():
    assert sp.simplify(natural_log(sp.E)) == 1


def test_common_log():
    assert common_log(100) == 2


def test_custom_logarithm():
    assert logarithm(8, 2) == 3


def test_invalid_logarithm_base():
    with pytest.raises(ValueError):
        logarithm(100, 1)


def test_invalid_logarithm_number():
    with pytest.raises(ValueError):
        logarithm(-10, 2)
