import sympy as sp


def simplify_fraction(numerator, denominator):
    """Simplify a fraction."""
    if denominator == 0:
        raise ZeroDivisionError("Denominator cannot be zero.")

    return sp.Rational(numerator, denominator)


def add_fractions(a, b):
    """Add two fractions."""
    return sp.Rational(a) + sp.Rational(b)


def subtract_fractions(a, b):
    """Subtract two fractions."""
    return sp.Rational(a) - sp.Rational(b)


def multiply_fractions(a, b):
    """Multiply two fractions."""
    return sp.Rational(a) * sp.Rational(b)


def divide_fractions(a, b):
    """Divide two fractions."""
    if sp.Rational(b) == 0:
        raise ZeroDivisionError("Cannot divide by zero.")

    return sp.Rational(a) / sp.Rational(b)


def fraction_to_decimal(value):
    """Convert a fraction to a decimal."""
    return sp.N(sp.Rational(value))


def decimal_to_fraction(value):
    """Convert a decimal to a simplified fraction."""
    return sp.Rational(str(value))


def improper_to_mixed(value):
    """Convert an improper fraction into a mixed fraction."""
    value = sp.Rational(value)

    whole = int(value)
    remainder = abs(value - whole)

    return whole, remainder


def mixed_to_improper(whole, numerator, denominator):
    """Convert a mixed fraction into an improper fraction."""
    if denominator == 0:
        raise ZeroDivisionError("Denominator cannot be zero.")

    sign = -1 if whole < 0 else 1

    return sp.Rational(
        sign * (abs(whole) * denominator + numerator),
        denominator
    )
