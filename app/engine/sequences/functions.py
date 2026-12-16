def arithmetic_nth_term(first_term, common_difference, n):
    """Calculate the nth term of an arithmetic progression."""
    if n < 1:
        raise ValueError("Term position must be at least 1.")

    return first_term + (n - 1) * common_difference


def arithmetic_sum(first_term, common_difference, n):
    """Calculate the sum of the first n terms of an arithmetic progression."""
    if n < 1:
        raise ValueError("Number of terms must be at least 1.")

    last_term = arithmetic_nth_term(first_term, common_difference, n)

    return (n / 2) * (first_term + last_term)


def arithmetic_common_difference(first_term, second_term):
    """Calculate the common difference between two consecutive terms."""
    return second_term - first_term

def geometric_nth_term(first_term, common_ratio, n):
    """Calculate the nth term of a geometric progression."""
    if n < 1:
        raise ValueError("Term position must be at least 1.")

    return first_term * (common_ratio ** (n - 1))


def geometric_sum(first_term, common_ratio, n):
    """Calculate the sum of the first n terms of a geometric progression."""
    if n < 1:
        raise ValueError("Number of terms must be at least 1.")

    if common_ratio == 1:
        return first_term * n

    return first_term * (1 - common_ratio ** n) / (1 - common_ratio)


def geometric_common_ratio(first_term, second_term):
    """Calculate the common ratio between consecutive terms."""
    if first_term == 0:
        raise ValueError("First term cannot be zero.")

    return second_term / first_term


def fibonacci_sequence(n):
    """Generate the first n Fibonacci terms."""
    if n < 0:
        raise ValueError("Number of terms cannot be negative.")

    sequence = []
    a, b = 0, 1

    for _ in range(n):
        sequence.append(a)
        a, b = b, a + b

    return sequence


def fibonacci_nth_term(n):
    """Calculate the nth Fibonacci term using zero-based indexing."""
    if n < 0:
        raise ValueError("Term index cannot be negative.")

    a, b = 0, 1

    for _ in range(n):
        a, b = b, a + b

    return a

from fractions import Fraction


def harmonic_sequence(n):
    """Generate the first n harmonic progression terms."""
    if n < 0:
        raise ValueError("Number of terms cannot be negative.")

    return [Fraction(1, i) for i in range(1, n + 1)]


def harmonic_nth_term(n):
    """Calculate the nth harmonic progression term."""
    if n < 1:
        raise ValueError("Term position must be at least 1.")

    return Fraction(1, n)


def harmonic_sum(n):
    """Calculate the sum of the first n harmonic terms."""
    if n < 0:
        raise ValueError("Number of terms cannot be negative.")

    return sum(harmonic_sequence(n), Fraction(0, 1))


import sympy as sp


def sum_integers(n):
    """Calculate 1 + 2 + ... + n."""
    if n < 0:
        raise ValueError("Upper limit cannot be negative.")

    return n * (n + 1) // 2


def sum_squares(n):
    """Calculate 1² + 2² + ... + n²."""
    if n < 0:
        raise ValueError("Upper limit cannot be negative.")

    return n * (n + 1) * (2 * n + 1) // 6


def sum_cubes(n):
    """Calculate 1³ + 2³ + ... + n³."""
    if n < 0:
        raise ValueError("Upper limit cannot be negative.")

    return (n * (n + 1) // 2) ** 2


def symbolic_summation(expression, variable, lower, upper):
    """Calculate a symbolic or finite mathematical summation."""
    if lower > upper:
        return 0

    symbol = sp.Symbol(variable)

    return sp.summation(
        sp.sympify(expression),
        (symbol, lower, upper)
    )

def infinite_geometric_sum(first_term, common_ratio):
    """Calculate the sum of a convergent infinite geometric series."""
    if abs(common_ratio) >= 1:
        raise ValueError(
            "Infinite geometric series converges only when |r| < 1."
        )

    return first_term / (1 - common_ratio)
