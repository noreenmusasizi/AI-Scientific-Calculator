import sympy as sp


def calculate_power(base, exponent):
    """Calculate a number raised to a given power."""
    return sp.sympify(base) ** sp.sympify(exponent)


def square(number):
    """Calculate the square of a number."""
    return sp.sympify(number) ** 2


def cube(number):
    """Calculate the cube of a number."""
    return sp.sympify(number) ** 3


def square_root(number):
    """Calculate the square root."""
    return sp.sqrt(number)


def cube_root(number):
    """Calculate the cube root."""
    return sp.real_root(number, 3)


def nth_root(number, n):
    """Calculate the nth root of a number."""
    if n == 0:
        raise ValueError("Root degree cannot be zero.")

    return sp.real_root(number, n)


def natural_log(number):
    """Calculate the natural logarithm."""
    return sp.log(number)


def common_log(number):
    """Calculate logarithm base 10."""
    return sp.log(number, 10)


def logarithm(number, base):
    """Calculate logarithm with a custom base."""
    if base <= 0 or base == 1:
        raise ValueError("Logarithm base must be positive and cannot be 1.")

    if number <= 0:
        raise ValueError("Logarithm argument must be positive.")

    return sp.log(number, base)
def exponential(number):
    """Calculate e raised to a given power."""
    return sp.exp(number)


def power_of_ten(exponent):
    """Calculate 10 raised to a given power."""
    return sp.Pow(10, exponent)


def expm1(number):
    """Calculate e^number - 1."""
    return sp.exp(number) - 1
