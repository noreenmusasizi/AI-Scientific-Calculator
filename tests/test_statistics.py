from app.engine.statistics.functions import (
    calculate_mean,
    calculate_median,
    calculate_mode,
    calculate_variance,
    calculate_standard_deviation,
    calculate_range,
)


data = [2, 4, 4, 4, 5, 5, 7, 9]


def test_calculate_mean():
    assert calculate_mean(data) == 5.0


def test_calculate_median():
    assert calculate_median(data) == 4.5


def test_calculate_mode():
    assert calculate_mode(data) == [4]


def test_calculate_variance():
    assert calculate_variance(data) == 4.0


def test_calculate_standard_deviation():
    assert calculate_standard_deviation(data) == 2.0


def test_calculate_range():
    assert calculate_range(data) == 7.0
