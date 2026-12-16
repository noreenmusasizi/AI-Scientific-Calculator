import pytest
import sympy as sp

from app.engine.constants import functions as constants
from app.engine.calculator import CalculatorEngine


def test_pi_constant():
    assert constants.get_constant("pi") == sp.pi


def test_e_constant():
    assert constants.get_constant("e") == sp.E


def test_tau_constant():
    assert constants.get_constant("tau") == 2 * sp.pi


def test_golden_ratio():
    assert constants.get_constant("phi") == (1 + sp.sqrt(5)) / 2


def test_square_root_constants():
    assert constants.get_constant("sqrt2") == sp.sqrt(2)
    assert constants.get_constant("sqrt3") == sp.sqrt(3)
    assert constants.get_constant("sqrt5") == sp.sqrt(5)


def test_natural_log_constants():
    assert constants.get_constant("ln2") == sp.log(2)
    assert constants.get_constant("ln10") == sp.log(10)


def test_unknown_constant():
    with pytest.raises(ValueError):
        constants.get_constant("unknown")


def test_invalid_constant_name():
    with pytest.raises(ValueError):
        constants.get_constant(123)


def test_constant_precision():
    result = constants.constant_value("pi", 15)
    assert result == sp.N(sp.pi, 15)


def test_invalid_precision():
    for precision in (0, 101, -1, 2.5, True):
        with pytest.raises(ValueError):
            constants.constant_value("pi", precision)


def test_list_constants():
    available = constants.list_constants()
    assert "pi" in available
    assert "e" in available
    assert "phi" in available


def test_calculator_integration():
    calc = CalculatorEngine()
    assert calc.execute("get_constant", "pi") == sp.pi
