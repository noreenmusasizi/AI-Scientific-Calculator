import math
import pytest

from app.engine.probability import functions as probability


def test_random_integer():
    result = probability.random_integer(1, 10)
    assert 1 <= result <= 10


def test_random_integer_invalid_range():
    with pytest.raises(ValueError):
        probability.random_integer(10, 1)


def test_random_decimal():
    result = probability.random_decimal(1.0, 5.0)
    assert 1.0 <= result <= 5.0


def test_random_decimal_invalid_range():
    with pytest.raises(ValueError):
        probability.random_decimal(5.0, 1.0)


def test_random_choice():
    result = probability.random_choice(["red", "blue", "green"])
    assert result in ["red", "blue", "green"]


def test_random_choice_empty_list():
    with pytest.raises(ValueError):
        probability.random_choice([])


def test_random_sample():
    result = probability.random_sample([1, 2, 3, 4, 5], 3)

    assert len(result) == 3
    assert len(set(result)) == 3
    assert all(item in [1, 2, 3, 4, 5] for item in result)


def test_random_sample_invalid_count():
    with pytest.raises(ValueError):
        probability.random_sample([1, 2, 3], 5)


def test_binomial_probability():
    result = probability.binomial_probability(5, 2, 0.5)
    assert result == pytest.approx(0.3125)


def test_binomial_probability_invalid_input():
    with pytest.raises(ValueError):
        probability.binomial_probability(5, 6, 0.5)


def test_binomial_distribution():
    result = probability.binomial_distribution(2, 0.5)

    assert result == pytest.approx([0.25, 0.5, 0.25])
    assert sum(result) == pytest.approx(1.0)


def test_normal_pdf():
    result = probability.normal_pdf(0)
    assert result == pytest.approx(1 / math.sqrt(2 * math.pi))


def test_normal_cdf():
    result = probability.normal_cdf(0)
    assert result == pytest.approx(0.5)


def test_normal_cdf_positive_value():
    result = probability.normal_cdf(1.96)
    assert result == pytest.approx(0.975, abs=0.001)


def test_normal_distribution_rejects_zero_standard_deviation():
    with pytest.raises(ValueError):
        probability.normal_pdf(0, 0, 0)

    with pytest.raises(ValueError):
        probability.normal_cdf(0, 0, 0)
