import pytest

from app.engine.modes import CalculatorModes


def test_default_settings():
    modes = CalculatorModes()

    assert modes.angle_mode == "RAD"
    assert modes.display_mode == "NORM"
    assert modes.calculation_mode == "SCI"


@pytest.mark.parametrize("mode", ["DEG", "RAD", "GRAD"])
def test_supported_angle_modes(mode):
    modes = CalculatorModes()
    modes.set_angle_mode(mode)

    assert modes.angle_mode == mode


def test_angle_mode_is_case_insensitive():
    modes = CalculatorModes()
    modes.set_angle_mode("deg")

    assert modes.angle_mode == "DEG"


@pytest.mark.parametrize("mode", ["INVALID", "", "TURN", None, 123])
def test_invalid_angle_mode(mode):
    modes = CalculatorModes()

    with pytest.raises(ValueError):
        modes.set_angle_mode(mode)


def test_display_mode():
    modes = CalculatorModes()
    modes.set_display_mode("FIX")

    assert modes.display_mode == "FIX"


def test_calculation_mode():
    modes = CalculatorModes()
    modes.set_calculation_mode("STAT")

    assert modes.calculation_mode == "STAT"


def test_decimal_places():
    modes = CalculatorModes()
    modes.set_decimal_places(4)

    assert modes.decimal_places == 4


def test_reset_settings():
    modes = CalculatorModes()

    modes.set_angle_mode("GRAD")
    modes.set_display_mode("FIX")
    modes.set_decimal_places(5)

    modes.reset_settings()

    assert modes.angle_mode == "RAD"
    assert modes.display_mode == "NORM"
    assert modes.decimal_places == 2
