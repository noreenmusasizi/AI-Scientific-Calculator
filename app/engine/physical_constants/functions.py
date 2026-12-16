"""Scientific and physical constants based on CODATA 2022."""

import sympy as sp


PHYSICAL_CONSTANTS = {
    "speed_of_light": {
        "symbol": "c",
        "value": 299792458,
        "unit": "m/s",
        "uncertainty": "Exact",
    },
    "gravitational_constant": {
        "symbol": "G",
        "value": 6.67430e-11,
        "unit": "m^3 kg^-1 s^-2",
        "uncertainty": "2.2e-5 relative",
    },
    "planck_constant": {
        "symbol": "h",
        "value": 6.62607015e-34,
        "unit": "J s",
        "uncertainty": "Exact",
    },
    "reduced_planck_constant": {
        "symbol": "hbar",
        "value": 1.054571817e-34,
        "unit": "J s",
        "uncertainty": "Exact",
    },
    "elementary_charge": {
        "symbol": "e",
        "value": 1.602176634e-19,
        "unit": "C",
        "uncertainty": "Exact",
    },
    "avogadro_constant": {
        "symbol": "NA",
        "value": 6.02214076e23,
        "unit": "mol^-1",
        "uncertainty": "Exact",
    },
    "boltzmann_constant": {
        "symbol": "kB",
        "value": 1.380649e-23,
        "unit": "J/K",
        "uncertainty": "Exact",
    },
    "electron_mass": {
        "symbol": "me",
        "value": 9.1093837139e-31,
        "unit": "kg",
        "uncertainty": "3.1e-10 relative",
    },
    "proton_mass": {
        "symbol": "mp",
        "value": 1.67262192595e-27,
        "unit": "kg",
        "uncertainty": "3.1e-10 relative",
    },
    "vacuum_permeability": {
        "symbol": "mu0",
        "value": 1.25663706127e-6,
        "unit": "N/A^2",
        "uncertainty": "1.6e-10 relative",
    },
    "vacuum_permittivity": {
        "symbol": "epsilon0",
        "value": 8.8541878188e-12,
        "unit": "F/m",
        "uncertainty": "1.6e-10 relative",
    },
}



def get_constant(name):
    """Return the numerical value of a physical constant."""
    if not isinstance(name, str):
        raise ValueError("Constant name must be a string.")

    key = name.strip().lower()

    if key not in PHYSICAL_CONSTANTS:
        raise ValueError(f"Unknown physical constant: {name}")

    value = PHYSICAL_CONSTANTS[key]["value"]

    if isinstance(value, int):
        return sp.Integer(value)

    return sp.Float(value)



def get_constant_info(name):
    """Return the value, symbol, unit and uncertainty of a constant."""
    if not isinstance(name, str):
        raise ValueError("Constant name must be a string.")

    key = name.strip().lower()

    if key not in PHYSICAL_CONSTANTS:
        raise ValueError(f"Unknown physical constant: {name}")

    info = PHYSICAL_CONSTANTS[key].copy()
    info["value"] = sp.Float(info["value"])

    return info


def list_constants():
    """Return all available physical constant names."""
    return tuple(PHYSICAL_CONSTANTS.keys())


def constant_value(name, precision=15):
    """Return a numerical approximation at the requested precision."""
    if (
        isinstance(precision, bool)
        or not isinstance(precision, int)
        or not 1 <= precision <= 100
    ):
        raise ValueError("Precision must be between 1 and 100.")

    return sp.N(get_constant(name), precision)
