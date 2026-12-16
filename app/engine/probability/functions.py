import math
import random


def random_integer(minimum: int = 0, maximum: int = 1) -> int:
    """Generate a random integer within an inclusive range."""
    if minimum > maximum:
        raise ValueError("Minimum cannot be greater than maximum.")

    return random.randint(minimum, maximum)


def random_decimal(minimum: float = 0.0, maximum: float = 1.0) -> float:
    """Generate a random decimal within a range."""
    if minimum > maximum:
        raise ValueError("Minimum cannot be greater than maximum.")

    return random.uniform(minimum, maximum)


def random_choice(items: list) -> object:
    """Select one random item from a non-empty list."""
    if not items:
        raise ValueError("Cannot select from an empty list.")

    return random.choice(items)


def random_sample(items: list, count: int) -> list:
    """Select a specified number of unique random items."""
    if count < 0 or count > len(items):
        raise ValueError("Invalid sample size.")

    return random.sample(items, count)


def binomial_probability(n: int, k: int, probability: float) -> float:
    """Calculate the probability of exactly k successes."""
    if not isinstance(n, int) or isinstance(n, bool) or n < 0:
        raise ValueError("n must be a non-negative integer.")

    if not isinstance(k, int) or isinstance(k, bool) or k < 0 or k > n:
        raise ValueError("k must be an integer between 0 and n.")

    if not 0 <= probability <= 1:
        raise ValueError("Probability must be between 0 and 1.")

    combinations = math.comb(n, k)

    return (
        combinations
        * probability**k
        * (1 - probability) ** (n - k)
    )


def binomial_distribution(n: int, probability: float) -> list[float]:
    """Return probabilities for every possible success count."""
    if not isinstance(n, int) or isinstance(n, bool) or n < 0:
        raise ValueError("n must be a non-negative integer.")

    if not 0 <= probability <= 1:
        raise ValueError("Probability must be between 0 and 1.")

    return [
        binomial_probability(n, k, probability)
        for k in range(n + 1)
    ]


def normal_pdf(
    x: float,
    mean: float = 0.0,
    standard_deviation: float = 1.0,
) -> float:
    """Calculate the normal probability density at x."""
    if standard_deviation <= 0:
        raise ValueError("Standard deviation must be positive.")

    exponent = -0.5 * ((x - mean) / standard_deviation) ** 2

    return (
        math.exp(exponent)
        / (standard_deviation * math.sqrt(2 * math.pi))
    )


def normal_cdf(
    x: float,
    mean: float = 0.0,
    standard_deviation: float = 1.0,
) -> float:
    """Calculate the probability that a normal variable is <= x."""
    if standard_deviation <= 0:
        raise ValueError("Standard deviation must be positive.")

    z_score = (x - mean) / (standard_deviation * math.sqrt(2))

    return 0.5 * (1 + math.erf(z_score))
