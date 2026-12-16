import math


def factorial(number):
    """Calculate the factorial of a non-negative integer."""
    if not isinstance(number, int) or isinstance(number, bool):
        raise ValueError("Factorial requires an integer.")

    if number < 0:
        raise ValueError("Factorial requires a non-negative integer.")

    return math.factorial(number)


def double_factorial(number):
    """Calculate the double factorial."""
    if not isinstance(number, int) or isinstance(number, bool):
        raise ValueError("Double factorial requires an integer.")

    if number < -1:
        raise ValueError("Double factorial requires an integer >= -1.")

    return math.prod(range(number, 0, -2))


def permutations(n, r):
    """Calculate permutations P(n, r)."""
    validate_inputs(n, r)
    return math.factorial(n) // math.factorial(n - r)


def combinations(n, r):
    """Calculate combinations C(n, r)."""
    validate_inputs(n, r)
    return math.comb(n, r)


def multinomial(values):
    """Calculate a multinomial coefficient."""
    if not isinstance(values, (list, tuple)):
        raise ValueError("Values must be a list or tuple.")

    if any(
        not isinstance(value, int)
        or isinstance(value, bool)
        or value < 0
        for value in values
    ):
        raise ValueError("All values must be non-negative integers.")

    total = sum(values)
    denominator = math.prod(math.factorial(value) for value in values)

    return math.factorial(total) // denominator


def validate_inputs(n, r):
    """Validate permutation and combination inputs."""
    if not isinstance(n, int) or isinstance(n, bool):
        raise ValueError("n must be an integer.")

    if not isinstance(r, int) or isinstance(r, bool):
        raise ValueError("r must be an integer.")

    if n < 0 or r < 0 or r > n:
        raise ValueError("Require 0 <= r <= n.")
