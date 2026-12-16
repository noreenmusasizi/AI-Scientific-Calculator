import pytest

from app.engine.unit_conversion.functions import (
    convert_units,
    convert_temperature,
    length_conversion,
    mass_conversion,
    area_conversion,
    volume_conversion,
    time_conversion,
    speed_conversion,
    pressure_conversion,
    energy_conversion,
    power_conversion,
    data_conversion,
    angle_conversion,
)


def test_length_conversion():
    assert length_conversion(100, "cm", "m") == 1


def test_mass_conversion():
    assert mass_conversion(1000, "g", "kg") == 1


def test_area_conversion():
    assert area_conversion(10000, "cm2", "m2") == 1


def test_volume_conversion():
    assert volume_conversion(1000, "ml", "l") == 1


def test_time_conversion():
    assert time_conversion(60, "min", "s") == 3600


def test_speed_conversion():
    assert round(speed_conversion(36, "km/h", "m/s"), 2) == 10


def test_pressure_conversion():
    assert round(pressure_conversion(1, "bar", "pa"), 2) == 100000


def test_energy_conversion():
    assert energy_conversion(1, "kwh", "j") == 3600000


def test_power_conversion():
    assert round(power_conversion(1, "kw", "w"), 2) == 1000


def test_data_conversion():
    assert data_conversion(1, "byte", "bit") == 8


def test_angle_conversion():
    assert angle_conversion(180, "degree", "radian") == pytest.approx(3.141592653589793)


def test_temperature_celsius_to_fahrenheit():
    assert convert_temperature(0, "C", "F") == 32


def test_temperature_fahrenheit_to_celsius():
    assert convert_temperature(32, "F", "C") == 0


def test_temperature_celsius_to_kelvin():
    assert convert_temperature(0, "C", "K") == pytest.approx(273.15)


def test_temperature_rejects_below_absolute_zero():
    with pytest.raises(ValueError):
        convert_temperature(-300, "C", "K")


def test_invalid_category():
    with pytest.raises(ValueError):
        convert_units(10, "m", "cm", "unknown")


def test_invalid_unit():
    with pytest.raises(ValueError):
        length_conversion(10, "m", "kg")


def test_non_numeric_value():
    with pytest.raises(ValueError):
        length_conversion("ten", "m", "cm")


def test_boolean_value_rejected():
    with pytest.raises(ValueError):
        length_conversion(True, "m", "cm")


def test_non_finite_value_rejected():
    with pytest.raises(ValueError):
        length_conversion(float("inf"), "m", "cm")
