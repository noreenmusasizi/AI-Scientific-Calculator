"""Unit conversion functions for the scientific calculator."""

LENGTH = {
    "mm": 0.001, "cm": 0.01, "m": 1.0, "km": 1000.0,
    "in": 0.0254, "ft": 0.3048, "yd": 0.9144,
    "mi": 1609.344,
}

MASS = {
    "mg": 0.000001, "g": 0.001, "kg": 1.0,
    "tonne": 1000.0, "oz": 0.028349523125,
    "lb": 0.45359237,
}

AREA = {
    "mm2": 0.000001, "cm2": 0.0001, "m2": 1.0,
    "km2": 1000000.0, "hectare": 10000.0,
    "acre": 4046.8564224,
}

VOLUME = {
    "ml": 0.001, "l": 1.0, "m3": 1000.0,
    "gallon_us": 3.785411784,
    "cup_us": 0.2365882365,
}

TIME = {
    "ms": 0.001, "s": 1.0, "min": 60.0,
    "h": 3600.0, "day": 86400.0,
    "week": 604800.0, "year": 31536000.0,
}

SPEED = {
    "m/s": 1.0, "km/h": 1 / 3.6,
    "mph": 0.44704, "knot": 0.5144444444,
}

PRESSURE = {
    "pa": 1.0, "kpa": 1000.0, "bar": 100000.0,
    "atm": 101325.0, "psi": 6894.757293,
    "mmhg": 133.3223874,
}

ENERGY = {
    "j": 1.0, "kj": 1000.0,
    "cal": 4.184, "kcal": 4184.0,
    "kwh": 3600000.0,
}

POWER = {
    "w": 1.0, "kw": 1000.0,
    "hp": 745.6998716,
}

DATA = {
    "bit": 1.0, "byte": 8.0,
    "kb": 8000.0, "mb": 8000000.0,
    "gb": 8000000000.0,
    "tb": 8000000000000.0,
}

ANGLE = {
    "degree": 1.0,
    "radian": 180 / 3.141592653589793,
    "gradian": 0.9,
}

CONVERSION_CATEGORIES = {
    "length": LENGTH,
    "mass": MASS,
    "area": AREA,
    "volume": VOLUME,
    "time": TIME,
    "speed": SPEED,
    "pressure": PRESSURE,
    "energy": ENERGY,
    "power": POWER,
    "data": DATA,
    "angle": ANGLE,
}


def convert_units(
    value: float,
    from_unit: str,
    to_unit: str,
    category: str,
) -> float:
    """Convert between units in the same category."""

    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise ValueError("Value must be numeric.")

    if not isinstance(value, (int, float)) or not __import__("math").isfinite(value):
        raise ValueError("Value must be finite.")

    category = category.lower()
    from_unit = from_unit.lower()
    to_unit = to_unit.lower()

    if category not in CONVERSION_CATEGORIES:
        raise ValueError("Unknown conversion category.")

    units = CONVERSION_CATEGORIES[category]

    if from_unit not in units or to_unit not in units:
        raise ValueError("Unknown unit for this category.")

    base_value = value * units[from_unit]
    return base_value / units[to_unit]


def convert_temperature(
    value: float,
    from_unit: str,
    to_unit: str,
) -> float:
    """Convert between Celsius, Fahrenheit and Kelvin."""

    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise ValueError("Temperature must be numeric.")

    import math

    if not math.isfinite(value):
        raise ValueError("Temperature must be finite.")

    from_unit = from_unit.upper()
    to_unit = to_unit.upper()

    if from_unit not in {"C", "F", "K"}:
        raise ValueError("Unknown source temperature unit.")

    if to_unit not in {"C", "F", "K"}:
        raise ValueError("Unknown target temperature unit.")

    if from_unit == "C":
        celsius = value
    elif from_unit == "F":
        celsius = (value - 32) * 5 / 9
    else:
        celsius = value - 273.15

    if celsius < -273.15:
        raise ValueError("Temperature cannot be below absolute zero.")

    if to_unit == "C":
        return celsius
    if to_unit == "F":
        return (celsius * 9 / 5) + 32

    return celsius + 273.15


def length_conversion(value: float, from_unit: str, to_unit: str) -> float:
    return convert_units(value, from_unit, to_unit, "length")


def mass_conversion(value: float, from_unit: str, to_unit: str) -> float:
    return convert_units(value, from_unit, to_unit, "mass")


def area_conversion(value: float, from_unit: str, to_unit: str) -> float:
    return convert_units(value, from_unit, to_unit, "area")


def volume_conversion(value: float, from_unit: str, to_unit: str) -> float:
    return convert_units(value, from_unit, to_unit, "volume")


def time_conversion(value: float, from_unit: str, to_unit: str) -> float:
    return convert_units(value, from_unit, to_unit, "time")


def speed_conversion(value: float, from_unit: str, to_unit: str) -> float:
    return convert_units(value, from_unit, to_unit, "speed")


def pressure_conversion(value: float, from_unit: str, to_unit: str) -> float:
    return convert_units(value, from_unit, to_unit, "pressure")


def energy_conversion(value: float, from_unit: str, to_unit: str) -> float:
    return convert_units(value, from_unit, to_unit, "energy")


def power_conversion(value: float, from_unit: str, to_unit: str) -> float:
    return convert_units(value, from_unit, to_unit, "power")


def data_conversion(value: float, from_unit: str, to_unit: str) -> float:
    return convert_units(value, from_unit, to_unit, "data")


def angle_conversion(value: float, from_unit: str, to_unit: str) -> float:
    return convert_units(value, from_unit, to_unit, "angle")
