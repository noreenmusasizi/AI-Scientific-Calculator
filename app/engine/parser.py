import sympy as sp

from tokenize import TokenError

from sympy.parsing.sympy_parser import (
    parse_expr,
    standard_transformations,
    implicit_multiplication_application,
    convert_xor,
)


TRANSFORMATIONS = standard_transformations + (
    implicit_multiplication_application,
    convert_xor,
)


def to_radians(angle, mode):
    """Convert an angle to radians."""
    if mode == "DEG":
        return sp.pi * angle / 180

    if mode == "GRAD":
        return sp.pi * angle / 200

    return angle


def from_radians(angle, mode):
    """Convert radians to the selected angle mode."""
    if mode == "DEG":
        return angle * 180 / sp.pi

    if mode == "GRAD":
        return angle * 200 / sp.pi

    return angle


def parse_expression(expression, mode="RAD"):
    """Convert a mathematical string into a SymPy expression."""

    if not isinstance(expression, str) or not expression.strip():
        raise ValueError("Expression must be a non-empty string.")

    if not isinstance(mode, str):
        raise ValueError("Mode must be DEG, RAD or GRAD.")

    mode = mode.upper()

    if mode not in ("DEG", "RAD", "GRAD"):
        raise ValueError("Mode must be DEG, RAD or GRAD.")

    def forward(function):
        return lambda x: function(to_radians(x, mode))

    def inverse(function):
        return lambda x: from_radians(function(x), mode)

    functions = {
        # Forward trigonometry
        "sin": forward(sp.sin),
        "cos": forward(sp.cos),
        "tan": forward(sp.tan),
        "sec": forward(lambda x: 1 / sp.cos(x)),
        "csc": forward(lambda x: 1 / sp.sin(x)),
        "cot": forward(lambda x: 1 / sp.tan(x)),

        # Inverse trigonometry
        "asin": inverse(sp.asin),
        "acos": inverse(sp.acos),
        "atan": inverse(sp.atan),
        "asec": inverse(lambda x: sp.acos(1 / x)),
        "acsc": inverse(lambda x: sp.asin(1 / x)),
        "acot": inverse(sp.acot),

        # Hyperbolic functions (independent of angle mode)
        "sinh": sp.sinh,
        "cosh": sp.cosh,
        "tanh": sp.tanh,
        "asinh": sp.asinh,
        "acosh": sp.acosh,
        "atanh": sp.atanh,

        # Other mathematical functions
        "sqrt": sp.sqrt,
        "log": sp.log,
        "ln": sp.log,
        "exp": sp.exp,
        "abs": sp.Abs,
        "factorial": sp.factorial,
    }

    try:
        return parse_expr(
            expression,
            local_dict=functions,
            transformations=TRANSFORMATIONS,
            evaluate=True,
        )

    except (SyntaxError, TypeError, ValueError, TokenError) as error:
        raise ValueError("Invalid mathematical expression.") from error
