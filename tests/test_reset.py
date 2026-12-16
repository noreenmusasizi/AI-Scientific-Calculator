import pytest

from app.engine.reset import CalculatorReset
from app.engine.modes import CalculatorModes


def test_clear_expression():
    reset = CalculatorReset()
    reset.expression = "25 + 35"

    reset.clear_expression()

    assert reset.expression == ""


def test_reset_session():
    reset = CalculatorReset()

    reset.expression = "10 * 5"
    reset.history.append("10 + 5")
    reset.ai_conversation.append("Explain algebra")

    reset.reset_session()

    assert reset.expression == ""
    assert reset.history == []
    assert reset.ai_conversation == []


def test_factory_reset():
    reset = CalculatorReset()
    modes = CalculatorModes()

    reset.expression = "20 + 30"
    reset.history.append("10 + 5")
    modes.set_angle_mode("DEG")
    modes.set_display_mode("FIX")

    reset.factory_reset(modes, confirmation=True)

    assert reset.expression == ""
    assert reset.history == []
    assert modes.angle_mode == "RAD"
    assert modes.display_mode == "NORM"


def test_factory_reset_requires_confirmation():
    reset = CalculatorReset()
    modes = CalculatorModes()

    with pytest.raises(ValueError):
        reset.factory_reset(modes)


def test_get_session_data():
    reset = CalculatorReset()

    reset.expression = "5 + 5"
    reset.history.append("2 + 3")

    data = reset.get_session_data()

    assert data["expression"] == "5 + 5"
    assert data["history"] == ["2 + 3"]
