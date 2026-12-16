"""Mathematical constants for the scientific calculator."""

import math
import sympy as sp


CONSTANTS = {
    "pi": sp.pi,
    "e": sp.E,
    "tau": 2 * sp.pi,
    "phi": (1 + sp.sqrt(5)) / 2,
    "sqrt2": sp.sqrt(2),
    "sqrt3": sp.sqrt(3),
    "sqrt5": sp.sqrt(5),
    "ln2": sp.log(2),
    "ln10": sp.log(10),
    "euler_gamma": sp.EulerGamma,
    "catalan": sp.Catalan,
    "infinity": sp.oo,
}


def get_constant(name):
    """Return a mathematical constant by name."""
    if not isinstance(name, str):
        raise ValueError("Constant name must be a string.")

    key = name.strip().lower()

    if key not in CONSTANTS:
        raise ValueError(f"Unknown mathematical constant: {name}")

    return CONSTANTS[key]


def list_constants():
    """Return all available mathematical constant names."""
    return tuple(CONSTANTS.keys())


def constant_value(name, precision=15):
    """Return a numerical approximation of a constant."""
    if (
        isinstance(precision, bool)
        or not isinstance(precision, int)
        or not 1 <= precision <= 100
    ):
        raise ValueError("Precision must be an integer between 1 and 100.")

    return sp.N(get_constant(name), precision)
