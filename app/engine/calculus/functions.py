import sympy as sp


def differentiate(expression, variable, order=1):
    """Calculate the derivative of an expression."""
    return sp.diff(expression, variable, order)


def integrate(expression, variable):
    """Calculate the indefinite integral."""
    return sp.integrate(expression, variable)


def definite_integral(expression, variable, lower, upper):
    """Calculate the definite integral."""
    return sp.integrate(expression, (variable, lower, upper))


def calculate_limit(expression, variable, point, direction="+-"):
    """Calculate the limit of an expression."""
    return sp.limit(expression, variable, point, dir=direction)


def partial_derivative(expression, variable):
    """Calculate a partial derivative."""
    return sp.diff(expression, variable)


def second_derivative(expression, variable):
    """Calculate the second derivative."""
    return sp.diff(expression, variable, 2)
