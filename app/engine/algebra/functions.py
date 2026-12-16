import sympy as sp


def simplify_expression(expression):
    """Simplify an algebraic expression."""
    return sp.simplify(expression)


def expand_expression(expression):
    """Expand an algebraic expression."""
    return sp.expand(expression)


def factor_expression(expression):
    """Factorise an algebraic expression."""
    return sp.factor(expression)


def solve_equation(equation, variable):
    """Solve an equation for a specified variable."""
    return sp.solve(equation, variable)


def differentiate_expression(expression, variable):
    """Differentiate an expression."""
    return sp.diff(expression, variable)


def integrate_expression(expression, variable):
    """Integrate an expression."""
    return sp.integrate(expression, variable)
