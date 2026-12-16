import pytest
from app.engine.sequences.functions import (
    fibonacci_sequence,
    fibonacci_nth_term,
)
from app.engine.sequences.functions import (
    arithmetic_nth_term,
    arithmetic_sum,
    arithmetic_common_difference,
)


def test_arithmetic_nth_term():
    assert arithmetic_nth_term(2, 3, 5) == 14


def test_arithmetic_sum():
    assert arithmetic_sum(2, 3, 5) == 40


def test_arithmetic_common_difference():
    assert arithmetic_common_difference(2, 5) == 3


def test_arithmetic_nth_term_first_position():
    assert arithmetic_nth_term(7, 4, 1) == 7


def test_arithmetic_nth_term_invalid_position():
    with pytest.raises(ValueError):
        arithmetic_nth_term(2, 3, 0)


def test_arithmetic_sum_invalid_terms():
    with pytest.raises(ValueError):
        arithmetic_sum(2, 3, 0)
from app.engine.sequences.functions import (
    geometric_nth_term,
    geometric_sum,
    geometric_common_ratio,
)


def test_geometric_nth_term():
    assert geometric_nth_term(2, 3, 4) == 54


def test_geometric_sum():
    assert geometric_sum(2, 3, 4) == 80


def test_geometric_sum_ratio_one():
    assert geometric_sum(5, 1, 4) == 20


def test_geometric_common_ratio():
    assert geometric_common_ratio(2, 6) == 3


def test_geometric_nth_term_invalid_position():
    with pytest.raises(ValueError):
        geometric_nth_term(2, 3, 0)


def test_geometric_sum_invalid_terms():
    with pytest.raises(ValueError):
        geometric_sum(2, 3, 0)


def test_geometric_common_ratio_zero_first_term():
    with pytest.raises(ValueError):
        geometric_common_ratio(0, 6)
