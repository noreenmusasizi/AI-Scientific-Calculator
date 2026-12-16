from decimal import (
    Decimal,
    ROUND_CEILING,
    ROUND_DOWN,
    ROUND_FLOOR,
    ROUND_HALF_EVEN,
    ROUND_HALF_UP,
    localcontext,
)


ROUNDING_MODES = {
    "half_up": ROUND_HALF_UP,
    "half_even": ROUND_HALF_EVEN,
    "toward_zero": ROUND_DOWN,
    "ceiling": ROUND_CEILING,
    "floor": ROUND_FLOOR,
}


def _to_decimal(value):
    if isinstance(value, bool):
        raise ValueError("Boolean values are not valid numbers.")

    try:
        number = Decimal(str(value))
    except Exception as exc:
        raise ValueError("Invalid numeric value.") from exc

    if not number.is_finite():
        raise ValueError("Number must be finite.")

    return number


def _validate_integer(value, name, minimum=0, maximum=100):
    if isinstance(value, bool) or not isinstance(value, int):
        raise ValueError(f"{name} must be an integer.")

    if not minimum <= value <= maximum:
        raise ValueError(
            f"{name} must be between {minimum} and {maximum}."
        )

    return value


def _get_rounding_mode(mode):
    if not isinstance(mode, str):
        raise ValueError("Rounding mode must be a string.")

    mode = mode.lower().strip()

    if mode not in ROUNDING_MODES:
        raise ValueError(
            f"Unsupported rounding mode: {mode}"
        )

    return ROUNDING_MODES[mode]


def round_to_decimal_places(
    value,
    decimal_places=2,
    rounding_mode="half_up",
):
    decimal_places = _validate_integer(
        decimal_places,
        "Decimal places",
    )

    number = _to_decimal(value)
    rounding = _get_rounding_mode(rounding_mode)

    quantum = Decimal("1").scaleb(-decimal_places)

    with localcontext() as context:
        context.prec = max(
            100,
            len(number.as_tuple().digits) + decimal_places + 10,
        )

        result = number.quantize(
            quantum,
            rounding=rounding,
        )

    return float(result)


def round_significant_figures(
    value,
    significant_digits=3,
    rounding_mode="half_up",
):
    significant_digits = _validate_integer(
        significant_digits,
        "Significant digits",
        minimum=1,
        maximum=100,
    )

    number = _to_decimal(value)

    if number == 0:
        return 0.0

    rounding = _get_rounding_mode(rounding_mode)

    exponent = number.adjusted() - significant_digits + 1
    quantum = Decimal("1").scaleb(exponent)

    with localcontext() as context:
        context.prec = max(
            100,
            len(number.as_tuple().digits) + significant_digits + 10,
        )

        result = number.quantize(
            quantum,
            rounding=rounding,
        )

    return float(result)


def format_fixed(
    value,
    decimal_places=2,
    rounding_mode="half_up",
):
    decimal_places = _validate_integer(
        decimal_places,
        "Decimal places",
    )

    number = _to_decimal(value)
    rounding = _get_rounding_mode(rounding_mode)

    quantum = Decimal("1").scaleb(-decimal_places)

    with localcontext() as context:
        context.prec = max(
            100,
            len(number.as_tuple().digits) + decimal_places + 10,
        )

        result = number.quantize(
            quantum,
            rounding=rounding,
        )

    return f"{result:.{decimal_places}f}"


def format_scientific(
    value,
    significant_digits=6,
    rounding_mode="half_up",
):
    significant_digits = _validate_integer(
        significant_digits,
        "Significant digits",
        minimum=1,
        maximum=100,
    )

    rounded = round_significant_figures(
        value,
        significant_digits,
        rounding_mode,
    )

    number = _to_decimal(rounded)

    return f"{number:.{significant_digits - 1}E}"


def format_engineering(
    value,
    significant_digits=6,
    rounding_mode="half_up",
):
    significant_digits = _validate_integer(
        significant_digits,
        "Significant digits",
        minimum=1,
        maximum=100,
    )

    number = _to_decimal(value)

    if number == 0:
        return f"{number:.{significant_digits - 1}f}E+0"

    exponent = (number.copy_abs().adjusted() // 3) * 3

    with localcontext() as context:
        context.prec = max(
            100,
            len(number.as_tuple().digits) + significant_digits + 10,
        )

        mantissa = number.scaleb(-exponent)

        mantissa = Decimal(
            str(
                round_significant_figures(
                    mantissa,
                    significant_digits,
                    rounding_mode,
                )
            )
        )

    if mantissa.copy_abs() >= 1000:
        mantissa /= Decimal(1000)
        exponent += 3

    return f"{mantissa}E{exponent:+d}"


def format_normal(
    value,
    significant_digits=10,
):
    significant_digits = _validate_integer(
        significant_digits,
        "Significant digits",
        minimum=1,
        maximum=100,
    )

    number = _to_decimal(value)

    if number == 0:
        return "0"

    exponent = number.copy_abs().adjusted()

    # Use scientific notation for very small or large numbers.
    if exponent < -4 or exponent >= significant_digits:
        return format(
            number,
            f".{significant_digits - 1}E",
        ).replace("E", "e")

    return format(
        number,
        f".{significant_digits}g",
    )


def format_number(
    value,
    mode="NORM",
    decimal_places=2,
    significant_digits=10,
    rounding_mode="half_up",
):
    if not isinstance(mode, str):
        raise ValueError("Display mode must be a string.")

    mode = mode.upper().strip()

    if mode == "FIX":
        return format_fixed(
            value,
            decimal_places,
            rounding_mode,
        )

    if mode == "SCI":
        return format_scientific(
            value,
            significant_digits,
            rounding_mode,
        )

    if mode == "ENG":
        return format_engineering(
            value,
            significant_digits,
            rounding_mode,
        )

    if mode == "NORM":
        return format_normal(
            value,
            significant_digits,
         )

    raise ValueError(f"Unsupported display mode: {mode}")


def remove_trailing_zeros(value):
    number = _to_decimal(value)

    if number == number.to_integral_value():
        return str(number.quantize(Decimal("1")))

    return format(number.normalize(), "f")
