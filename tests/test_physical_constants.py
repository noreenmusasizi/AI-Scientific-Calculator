import pytest
import sympy as sp

from app.engine.physical_constants import functions as pc


def test_all_constants_available():
    assert len(pc.list_constants()) == 11


def test_speed_of_light():
    assert pc.get_constant("speed_of_light") == 299792458


def test_planck_constant():
    assert sp.N(pc.get_constant("planck_constant"), 15) == sp.N(
        6.62607015e-34, 15
    )


def test_elementary_charge():
    assert pc.get_constant("elementary_charge") == sp.Float(1.602176634e-19)


def test_avogadro_constant():
    assert pc.get_constant("avogadro_constant") == sp.Float(6.02214076e23)


def test_boltzmann_constant():
    assert pc.get_constant("boltzmann_constant") == sp.Float(1.380649e-23)


def test_gravitational_constant():
    assert pc.get_constant("gravitational_constant") > 0


def test_electron_mass():
    assert pc.get_constant("electron_mass") > 0


def test_proton_mass():
    assert pc.get_constant("proton_mass") > 0


def test_constant_information():
    info = pc.get_constant_info("speed_of_light")
    assert info["symbol"] == "c"
    assert info["unit"] == "m/s"
    assert info["uncertainty"] == "Exact"


def test_unknown_constant():
    with pytest.raises(ValueError):
        pc.get_constant("unknown")


def test_invalid_constant_name():
    with pytest.raises(ValueError):
        pc.get_constant(123)


def test_constant_precision():
    result = pc.constant_value("speed_of_light", 15)
    assert result == sp.N(299792458, 15)


def test_invalid_precision():
    for precision in (0, -1, 101, 2.5, True):
        with pytest.raises(ValueError):
            pc.constant_value("speed_of_light", precision)


def test_list_constants():
    names = pc.list_constants()
    assert "speed_of_light" in names
    assert "planck_constant" in names
    assert "avogadro_constant" in names
