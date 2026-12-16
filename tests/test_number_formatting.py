import pytest

from app.engine.number_formatting.functions import (
    round_to_decimal_places,
    round_significant_figures,
    format_fixed,
    format_scientific,
    format_engineering,
    format_normal,
    format_number,
    remove_trailing_zeros,
)


def test_round_to_decimal_places():
    assert round_to_decimal_places(12.345, 2) == 12.35


def test_round_to_zero_decimal_places():
    assert round_to_decimal_places(12.8, 0) == 13.0


def test_round_negative_number():
    assert round_to_decimal_places(-12.345, 2) == -12.35


def test_round_half_even():
    assert round_to_decimal_places(
        2.5, 0, "half_even"
    ) == 2.0


def test_round_half_even_up():
    assert round_to_decimal_places(
        3.5, 0, "half_even"
    ) == 4.0


def test_round_toward_zero():
    assert round_to_decimal_places(
        2.89, 1, "toward_zero"
    ) == 2.8


def test_round_ceiling():
    assert round_to_decimal_places(
        2.81, 1, "ceiling"
    ) == 2.9


def test_round_floor():
    assert round_to_decimal_places(
        2.89, 1, "floor"
    ) == 2.8


def test_significant_figures():
    assert round_significant_figures(12345, 3) == 12300.0


def test_significant_figures_small_number():
    assert round_significant_figures(0.0012345, 3) == 0.00123


def test_significant_figures_zero():
    assert round_significant_figures(0, 4) == 0.0


def test_fixed_format():
    assert format_fixed(12.5, 2) == "12.50"


def test_fixed_format_zero_decimal_places():
    assert format_fixed(12.8, 0) == "13"


def test_fixed_format_preserves_trailing_zeros():
    assert format_fixed(5, 3) == "5.000"


def test_scientific_format():
    assert format_scientific(12345, 3) == "1.23E+4"


def test_scientific_small_number():
    assert format_scientific(0.00123, 3) == "1.23E-3"


def test_engineering_format():
    assert format_engineering(12345, 4) == "12.35E+3"


def test_engineering_small_number():
    assert format_engineering(0.00123, 3) == "1.23E-3"


def test_normal_format():
    assert format_normal(123.456, 5) == "123.46"


def test_normal_scientific_threshold():
    assert format_normal(0.000001234, 4) == "1.234e-6"


def test_format_number_fix():
    assert format_number(12.345, mode="FIX", decimal_places=2) == "12.35"


def test_format_number_sci():
    assert format_number(
        12345,
        mode="SCI",
        significant_digits=3,
    ) == "1.23E+4"


def test_format_number_eng():
    assert format_number(
        12345,
        mode="ENG",
        significant_digits=4,
    ) == "12.35E+3"


def test_format_number_norm():
    assert format_number(
        123.456,
        mode="NORM",
        significant_digits=5,
    ) == "123.46"


def test_remove_trailing_zeros():
    assert remove_trailing_zeros(12.5000) == "12.5"


def test_remove_trailing_zeros_integer():
    assert remove_trailing_zeros(12.0) == "12"


@pytest.mark.parametrize(
    "value",
    [float("nan"), float("inf"), float("-inf")],
)
def test_reject_non_finite_values(value):
    with pytest.raises(ValueError):
        format_fixed(value)


def test_reject_boolean():
    with pytest.raises(ValueError):
        format_fixed(True)


def test_reject_invalid_rounding_mode():
    with pytest.raises(ValueError):
        round_to_decimal_places(2.5, 2, "invalid")


def test_reject_negative_decimal_places():
    with pytest.raises(ValueError):
        format_fixed(2.5, -1)


def test_reject_zero_significant_digits():
    with pytest.raises(ValueError):
        format_scientific(2.5, 0)


def test_reject_invalid_display_mode():
    with pytest.raises(ValueError):
        format_number(12.5, mode="UNKNOWN")
