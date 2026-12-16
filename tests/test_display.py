import pytest

from app.engine.display.formatter import CalculatorDisplay
from app.engine.modes import CalculatorModes


@pytest.fixture
def display():
    modes = CalculatorModes()
    return CalculatorDisplay(modes), modes


def test_normal_display(display):
    formatter, modes = display
    modes.set_display_mode("NORM")
    modes.set_decimal_places(4)

    assert formatter.format_result(123.4500) == "123.45"


def test_fixed_display(display):
    formatter, modes = display
    modes.set_display_mode("FIX")
    modes.set_decimal_places(2)

    assert formatter.format_result(123.456) == "123.46"


def test_scientific_display(display):
    formatter, modes = display
    modes.set_display_mode("SCI")
    modes.set_decimal_places(2)

    assert formatter.format_result(12345.678) == "1.23e+04"


def test_engineering_display(display):
    formatter, modes = display
    modes.set_display_mode("ENG")
    modes.set_decimal_places(2)

    assert formatter.format_result(12345.678) == "12.35e+3"


def test_zero_display(display):
    formatter, modes = display
    modes.set_display_mode("ENG")

    assert formatter.format_result(0) == "0"


def test_symbolic_result(display):
    formatter, modes = display

    assert formatter.format_result("sqrt(2)") == "sqrt(2)"
