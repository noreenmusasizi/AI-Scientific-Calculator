import sympy as sp


def create_complex(real, imaginary):
    return sp.sympify(real) + sp.sympify(imaginary) * sp.I


def add_complex(first, second):
    return sp.sympify(first) + sp.sympify(second)


def subtract_complex(first, second):
    return sp.sympify(first) - sp.sympify(second)


def multiply_complex(first, second):
    return sp.expand(sp.sympify(first) * sp.sympify(second))


def divide_complex(first, second):
    second = sp.sympify(second)

    if second == 0:
        raise ValueError("Cannot divide by zero.")

    return sp.sympify(first) / second


def conjugate(number):
    return sp.conjugate(sp.sympify(number))


def modulus(number):
    return sp.Abs(sp.sympify(number))


def argument(number):
    number = sp.sympify(number)

    if number == 0:
        raise ValueError("Zero has no defined argument.")

    return sp.arg(number)


def real_part(number):
    return sp.re(sp.sympify(number))


def imaginary_part(number):
    return sp.im(sp.sympify(number))


def complex_power(number, exponent):
    return sp.sympify(number) ** sp.sympify(exponent)


def complex_root(number, degree):
    if degree == 0:
        raise ValueError("Root degree cannot be zero.")

    return sp.root(sp.sympify(number), degree)


def rectangular_to_polar(number):
    number = sp.sympify(number)

    return {
        "modulus": sp.Abs(number),
        "argument": sp.arg(number),
    }


def polar_to_rectangular(radius, angle):
    radius = sp.sympify(radius)
    angle = sp.sympify(angle)

    if radius < 0:
        raise ValueError("Radius cannot be negative.")

    return sp.simplify(
        radius * (sp.cos(angle) + sp.I * sp.sin(angle))
    )
