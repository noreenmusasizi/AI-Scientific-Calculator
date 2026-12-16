import pytest

from app.engine.base_n.functions import (
    convert_number,
    add,
    subtract,
    multiply,
    divide,
    bitwise_and,
    bitwise_or,
    bitwise_xor,
    bitwise_not,
    left_shift,
    right_shift,
)


def test_binary_to_decimal():
    assert convert_number("1010", "BIN", "DEC") == "10"


def test_decimal_to_binary():
    assert convert_number("10", "DEC", "BIN") == "1010"


def test_decimal_to_hexadecimal():
    assert convert_number("255", "DEC", "HEX") == "FF"


def test_hexadecimal_to_decimal():
    assert convert_number("FF", "HEX", "DEC") == "255"


def test_decimal_to_octal():
    assert convert_number("64", "DEC", "OCT") == "100"


def test_binary_addition():
    assert add("1010", "0101", "BIN") == "1111"


def test_binary_subtraction():
    assert subtract("1010", "0011", "BIN") == "111"


def test_hexadecimal_multiplication():
    assert multiply("A", "2", "HEX") == "14"


def test_decimal_division():
    assert divide("20", "4", "DEC") == "5"


def test_division_by_zero():
    with pytest.raises(ValueError):
        divide("10", "0", "DEC")


def test_invalid_base():
    with pytest.raises(ValueError):
        convert_number("10", "INVALID", "DEC")


def test_invalid_number():
    with pytest.raises(ValueError):
        convert_number("102", "BIN", "DEC")


def test_bitwise_and():
    assert bitwise_and(12, 10) == 8


def test_bitwise_or():
    assert bitwise_or(12, 10) == 14


def test_bitwise_xor():
    assert bitwise_xor(12, 10) == 6


def test_bitwise_not():
    assert bitwise_not(0, 8) == 255


def test_left_shift():
    assert left_shift(5, 2) == 20


def test_right_shift():
    assert right_shift(20, 2) == 5
