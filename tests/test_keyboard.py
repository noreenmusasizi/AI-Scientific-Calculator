import pytest

from app.engine.keyboard import CalculatorKeyboard
from app.engine.calculator import calculator


def test_number_input():
    keyboard = CalculatorKeyboard()

    keyboard.input_key("1")
    keyboard.input_key("2")
    keyboard.input_key("3")

    assert keyboard.get_expression() == "123"


def test_operator_input():
    keyboard = CalculatorKeyboard()

    for key in "10+5":
        keyboard.input_key(key)

    assert keyboard.get_expression() == "10+5"


def test_parentheses_input():
    keyboard = CalculatorKeyboard()

    for key in "(2+3)*4":
        keyboard.input_key(key)

    assert keyboard.get_expression() == "(2+3)*4"


def test_delete_last_character():
    keyboard = CalculatorKeyboard()

    for key in "1234":
        keyboard.input_key(key)

    keyboard.input_key("DEL")

    assert keyboard.get_expression() == "123"


def test_clear_expression():
    keyboard = CalculatorKeyboard()

    for key in "1234":
        keyboard.input_key(key)

    keyboard.input_key("AC")

    assert keyboard.get_expression() == ""


def test_decimal_input():
    keyboard = CalculatorKeyboard()

    for key in "3.14":
        keyboard.input_key(key)

    assert keyboard.get_expression() == "3.14"


def test_submit_expression():
    keyboard = CalculatorKeyboard()

    for key in "10+5":
        keyboard.input_key(key)

    result = keyboard.submit(calculator)

    assert result == 15


def test_empty_expression():
    keyboard = CalculatorKeyboard()

    with pytest.raises(ValueError):
        keyboard.submit(calculator)


def test_unsupported_key():
    keyboard = CalculatorKeyboard()

    with pytest.raises(ValueError):
        keyboard.input_key("X")
