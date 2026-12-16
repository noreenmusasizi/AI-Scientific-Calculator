import sympy as sp


def parse_equation(equation, variable):
    """Convert an equation string into a mathematical expression."""

    if not isinstance(equation, str) or equation.count("=") != 1:
        raise ValueError("Enter a valid equation containing exactly one '='.")

    if not isinstance(variable, str) or not variable.isidentifier():
        raise ValueError("Variable must be a valid identifier.")

    symbol = sp.Symbol(variable)

    left, right = equation.split("=")

    expression = sp.sympify(left) - sp.sympify(right)

    return expression, symbol


def classify_equation(equation, variable):
    """Identify the degree of a polynomial equation."""

    expression, symbol = parse_equation(equation, variable)

    try:
        polynomial = sp.Poly(expression, symbol)
    except sp.PolynomialError as error:
        raise ValueError("Equation must be polynomial.") from error

    degree = polynomial.degree()

    if degree == 1:
        return "linear"

    if degree == 2:
        return "quadratic"

    if degree == 3:
        return "cubic"

    return f"polynomial_degree_{degree}"


def solve_linear(equation, variable):
    return sp.solve(parse_equation(equation, variable)[0], sp.Symbol(variable))


def solve_quadratic(equation, variable):
    return sp.solve(parse_equation(equation, variable)[0], sp.Symbol(variable))


def solve_cubic(equation, variable):
    return sp.solve(parse_equation(equation, variable)[0], sp.Symbol(variable))


def solve_polynomial(equation, variable):
    return sp.solve(parse_equation(equation, variable)[0], sp.Symbol(variable))


def solve_simultaneous(equations, variables):
    if not isinstance(equations, (list, tuple)) or not equations:
        raise ValueError("Provide at least one equation.")

    if not isinstance(variables, (list, tuple)) or not variables:
        raise ValueError("Provide at least one variable.")

    symbols = sp.symbols(variables)

    expressions = []

    for equation in equations:
        if not isinstance(equation, str) or equation.count("=") != 1:
            raise ValueError("Every equation must contain exactly one '='.")

        left, right = equation.split("=")

        expressions.append(sp.sympify(left) - sp.sympify(right))

    return sp.solve(expressions, symbols)


def numerical_solution(equation, variable, initial_guess=1):
    expression, symbol = parse_equation(equation, variable)

    return sp.nsolve(expression, symbol, initial_guess)
