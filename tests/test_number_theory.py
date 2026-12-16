import pytest

from app.engine.number_theory import functions as nt


def test_gcd():
    assert nt.gcd(48, 18) == 6
    assert nt.gcd(7, 13) == 1


def test_lcm():
    assert nt.lcm(12, 18) == 36
    assert nt.lcm(5, 7) == 35


def test_is_prime():
    assert nt.is_prime(2) is True
    assert nt.is_prime(17) is True
    assert nt.is_prime(20) is False
    assert nt.is_prime(1) is False


def test_is_prime_invalid_input():
    with pytest.raises(ValueError):
        nt.is_prime(2.5)


def test_prime_factorization():
    assert nt.prime_factorization(60) == {
        2: 2,
        3: 1,
        5: 1,
    }


def test_prime_factorization_invalid_input():
    with pytest.raises(ValueError):
        nt.prime_factorization(1)


def test_modular_add():
    assert nt.modular_add(8, 5, 3) == 1


def test_modular_subtract():
    assert nt.modular_subtract(8, 5, 3) == 0


def test_modular_multiply():
    assert nt.modular_multiply(7, 6, 5) == 2


def test_modular_power():
    assert nt.modular_power(2, 3, 5) == 3


def test_modular_power_negative_exponent():
    with pytest.raises(ValueError):
        nt.modular_power(2, -1, 5)


def test_modular_zero_modulus():
    with pytest.raises(ValueError):
        nt.modular_add(2, 3, 0)


def test_remainder():
    assert nt.remainder(17, 5) == 2


def test_remainder_by_zero():
    with pytest.raises(ValueError):
        nt.remainder(10, 0)


def test_divisors():
    assert nt.divisors(12) == [1, 2, 3, 4, 6, 12]


def test_divisors_invalid_input():
    with pytest.raises(ValueError):
        nt.divisors(0)


def test_are_coprime():
    assert nt.are_coprime(8, 15) is True
    assert nt.are_coprime(12, 18) is False
