import math


def gcd(a: int, b: int) -> int:
    """Calculate the greatest common divisor."""
    return math.gcd(a, b)


def lcm(a: int, b: int) -> int:
    """Calculate the least common multiple."""
    return math.lcm(a, b)


def is_prime(number: int) -> bool:
    """Check whether a number is prime."""
    if not isinstance(number, int) or isinstance(number, bool):
        raise ValueError("Input must be an integer.")

    if number < 2:
        return False

    if number == 2:
        return True

    if number % 2 == 0:
        return False

    for divisor in range(3, math.isqrt(number) + 1, 2):
        if number % divisor == 0:
            return False

    return True


def prime_factorization(number: int) -> dict[int, int]:
    """Return prime factors and their exponents."""
    if not isinstance(number, int) or isinstance(number, bool):
        raise ValueError("Input must be an integer.")

    if number < 2:
        raise ValueError("Input must be an integer greater than 1.")

    factors = {}
    divisor = 2

    while divisor * divisor <= number:
        while number % divisor == 0:
            factors[divisor] = factors.get(divisor, 0) + 1
            number //= divisor

        divisor = 3 if divisor == 2 else divisor + 2

    if number > 1:
        factors[number] = factors.get(number, 0) + 1

    return factors


def modular_add(a: int, b: int, modulus: int) -> int:
    """Calculate modular addition."""
    if modulus <= 0:
        raise ValueError("Modulus must be positive.")

    return (a + b) % modulus


def modular_subtract(a: int, b: int, modulus: int) -> int:
    """Calculate modular subtraction."""
    if modulus <= 0:
        raise ValueError("Modulus must be positive.")

    return (a - b) % modulus


def modular_multiply(a: int, b: int, modulus: int) -> int:
    """Calculate modular multiplication."""
    if modulus <= 0:
        raise ValueError("Modulus must be positive.")

    return (a * b) % modulus


def modular_power(base: int, exponent: int, modulus: int) -> int:
    """Calculate modular exponentiation."""
    if modulus <= 0:
        raise ValueError("Modulus must be positive.")

    if exponent < 0:
        raise ValueError("Exponent cannot be negative.")

    return pow(base, exponent, modulus)


def remainder(a: int, b: int) -> int:
    """Calculate the remainder."""
    if b == 0:
        raise ValueError("Cannot divide by zero.")

    return a % b


def divisors(number: int) -> list[int]:
    """Return all positive divisors of a positive integer."""
    if not isinstance(number, int) or isinstance(number, bool) or number <= 0:
        raise ValueError("Input must be a positive integer.")

    result = []

    for divisor in range(1, math.isqrt(number) + 1):
        if number % divisor == 0:
            result.append(divisor)

            if divisor != number // divisor:
                result.append(number // divisor)

    return sorted(result)


def are_coprime(a: int, b: int) -> bool:
    """Check whether two integers are coprime."""
    return math.gcd(a, b) == 1
