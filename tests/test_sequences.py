import pytest
from app.engine.sequences.functions import infinite_geometric_sum
from app.engine.sequences.functions import (
    sum_integers,
    sum_squares,
    sum_cubes,
    symbolic_summation,
)
from app.engine.sequences.functions import (
    harmonic_sequence,
    harmonic_nth_term,
    harmonic_sum,
)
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


def test_fibonacci_sequence():
    assert fibonacci_sequence(8) == [0, 1, 1, 2, 3, 5, 8, 13]


def test_fibonacci_nth_term():
    assert fibonacci_nth_term(6) == 8


def test_fibonacci_zero_terms():
    assert fibonacci_sequence(0) == []


def test_fibonacci_negative_terms():
    with pytest.raises(ValueError):
        fibonacci_sequence(-1)


def test_fibonacci_negative_index():
    with pytest.raises(ValueError):
        fibonacci_nth_term(-1)


def test_fibonacci_first_term():
    assert fibonacci_nth_term(0) == 0

from fractions import Fraction


def test_harmonic_sequence():
    assert harmonic_sequence(4) == [
        Fraction(1, 1),
        Fraction(1, 2),
        Fraction(1, 3),
        Fraction(1, 4),
    ]


def test_harmonic_nth_term():
    assert harmonic_nth_term(4) == Fraction(1, 4)


def test_harmonic_sum():
    assert harmonic_sum(3) == Fraction(11, 6)


def test_harmonic_sequence_zero_terms():
    assert harmonic_sequence(0) == []


def test_harmonic_sum_zero_terms():
    assert harmonic_sum(0) == 0


def test_harmonic_nth_term_invalid_position():
    with pytest.raises(ValueError):
        harmonic_nth_term(0)


def test_harmonic_sequence_negative_terms():
    with pytest.raises(ValueError):
        harmonic_sequence(-1)


def test_harmonic_sum_negative_terms():
    with pytest.raises(ValueError):
        harmonic_sum(-1)

def test_sum_integers():
    assert sum_integers(5) == 15


def test_sum_squares():
    assert sum_squares(3) == 14


def test_sum_cubes():
    assert sum_cubes(3) == 36


def test_symbolic_summation():
    assert symbolic_summation("k", "k", 1, 5) == 15


def test_symbolic_squares():
    assert symbolic_summation("k**2", "k", 1, 3) == 14


def test_symbolic_empty_range():
    assert symbolic_summation("k", "k", 5, 1) == 0


def test_sum_integers_negative():
    with pytest.raises(ValueError):
        sum_integers(-1)


def test_sum_squares_negative():
    with pytest.raises(ValueError):
        sum_squares(-1)


def test_sum_cubes_negative():
    with pytest.raises(ValueError):
        sum_cubes(-1)

def test_infinite_geometric_sum():
    assert infinite_geometric_sum(2, 0.5) == 4


def test_infinite_geometric_sum_negative_ratio():
    assert infinite_geometric_sum(2, -0.5) == pytest.approx(4 / 3)


def test_infinite_geometric_sum_zero_ratio():
    assert infinite_geometric_sum(5, 0) == 5


def test_infinite_geometric_sum_ratio_one():
    with pytest.raises(ValueError):
        infinite_geometric_sum(2, 1)


def test_infinite_geometric_sum_ratio_greater_than_one():
    with pytest.raises(ValueError):
        infinite_geometric_sum(2, 2)


def test_infinite_geometric_sum_negative_ratio_below_minus_one():
    with pytest.raises(ValueError):
        infinite_geometric_sum(2, -2)
