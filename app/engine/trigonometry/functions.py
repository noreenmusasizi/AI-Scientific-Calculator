import sympy as sp


def sin(x):
    return sp.sin(x)


def cos(x):
    return sp.cos(x)


def tan(x):
    return sp.tan(x)


def sec(x):
    return 1 / sp.cos(x)


def csc(x):
    return 1 / sp.sin(x)


def cot(x):
    return 1 / sp.tan(x)


def asin(x):
    return sp.asin(x)


def acos(x):
    return sp.acos(x)


def atan(x):
    return sp.atan(x)


def asec(x):
    x = sp.sympify(x)
    return sp.acos(1 / x)


def acsc(x):
    x = sp.sympify(x)
    return sp.asin(1 / x)


def acot(x):
    x = sp.sympify(x)
    return sp.acot(x)

def sinh(x):
    return sp.sinh(x)


def cosh(x):
    return sp.cosh(x)


def tanh(x):
    return sp.tanh(x)


def asinh(x):
    return sp.asinh(x)


def acosh(x):
    return sp.acosh(x)


def atanh(x):
    return sp.atanh(x)


def to_radians(angle):
    return sp.rad(angle)


def to_degrees(angle):
    return sp.deg(angle)

def calculate_trig(function, angle, mode="RAD"):
    """Calculate trigonometric and inverse trigonometric functions."""

    angle = sp.sympify(angle)
    mode = mode.upper()

    if mode not in ("DEG", "RAD"):
        raise ValueError("Mode must be DEG or RAD.")

    forward_functions = {
        "sin": sp.sin,
        "cos": sp.cos,
        "tan": sp.tan,
    }

    inverse_functions = {
        "asin": sp.asin,
        "acos": sp.acos,
        "atan": sp.atan,
    }

    if function in forward_functions:
        if mode == "DEG":
            angle = sp.pi * angle / 180

        return forward_functions[function](angle)

    if function in inverse_functions:
        result = inverse_functions[function](angle)

        if mode == "DEG":
            result = result * 180 / sp.pi

        return result

    raise ValueError("Unsupported trigonometric function.")
