BASES = {
    "BIN": 2,
    "OCT": 8,
    "DEC": 10,
    "HEX": 16,
}


def validate_base(base):
    base = base.upper()

    if base not in BASES:
        raise ValueError("Base must be BIN, OCT, DEC or HEX.")

    return BASES[base]


def convert_number(number, from_base, to_base):
    source = validate_base(from_base)
    target = validate_base(to_base)

    try:
        decimal_value = int(str(number), source)
    except ValueError as error:
        raise ValueError("Invalid number for the selected source base.") from error

    return format_number(decimal_value, target)


def format_number(number, base):
    digits = "0123456789ABCDEF"

    if number == 0:
        return "0"

    sign = "-" if number < 0 else ""
    number = abs(number)
    result = ""

    while number:
        result = digits[number % base] + result
        number //= base

    return sign + result


def add(first, second, base="DEC"):
    base_value = validate_base(base)
    return format_number(
        int(str(first), base_value) + int(str(second), base_value),
        base_value,
    )


def subtract(first, second, base="DEC"):
    base_value = validate_base(base)
    return format_number(
        int(str(first), base_value) - int(str(second), base_value),
        base_value,
    )


def multiply(first, second, base="DEC"):
    base_value = validate_base(base)
    return format_number(
        int(str(first), base_value) * int(str(second), base_value),
        base_value,
    )


def divide(first, second, base="DEC"):
    base_value = validate_base(base)
    divisor = int(str(second), base_value)

    if divisor == 0:
        raise ValueError("Cannot divide by zero.")

    dividend = int(str(first), base_value)

    return format_number(dividend // divisor, base_value)


def bitwise_and(first, second):
    return first & second


def bitwise_or(first, second):
    return first | second


def bitwise_xor(first, second):
    return first ^ second


def bitwise_not(number, width=32):
    if width <= 0:
        raise ValueError("Width must be positive.")

    mask = (1 << width) - 1
    return (~number) & mask


def left_shift(number, positions):
    if positions < 0:
        raise ValueError("Shift positions cannot be negative.")

    return number << positions


def right_shift(number, positions):
    if positions < 0:
        raise ValueError("Shift positions cannot be negative.")

    return number >> positions
