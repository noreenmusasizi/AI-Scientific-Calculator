import sympy as sp


def explain_linear(equation, variable):
    """Generate steps for solving a linear equation."""

    x = sp.Symbol(variable)

    if equation.count("=") != 1:
        raise ValueError("Enter a valid equation.")

    left, right = equation.split("=")

    left = sp.sympify(left)
    right = sp.sympify(right)

    expression = sp.expand(left - right)
    polynomial = sp.Poly(expression, x)

    if polynomial.degree() != 1:
        raise ValueError("This is not a linear equation.")

    a, b = polynomial.all_coeffs()

    if a == 0:
        raise ValueError("Coefficient cannot be zero.")

    steps = [
        f"Original equation: {sp.sstr(left)} = {sp.sstr(right)}",
        f"Move all terms to one side: {sp.sstr(expression)} = 0",
        f"Identify coefficients: a = {a}, b = {b}",
        f"Isolate the variable: {x} = -({b}) / ({a})",
    ]

    solution = sp.simplify(-b / a)

    steps.append(f"Final answer: {x} = {solution}")

    return {
        "type": "linear",
        "steps": steps,
        "answer": {x: solution},
    }


def explain_quadratic(equation, variable):
    """Generate steps for solving a quadratic equation."""

    x = sp.Symbol(variable)

    if equation.count("=") != 1:
        raise ValueError("Enter a valid equation.")

    left, right = equation.split("=")

    left = sp.sympify(left)
    right = sp.sympify(right)

    expression = sp.expand(left - right)
    polynomial = sp.Poly(expression, x)

    if polynomial.degree() != 2:
        raise ValueError("This is not a quadratic equation.")

    a, b, c = polynomial.all_coeffs()

    discriminant = sp.simplify(b**2 - 4*a*c)

    solution_1 = sp.simplify(
        (-b + sp.sqrt(discriminant)) / (2*a)
    )

    solution_2 = sp.simplify(
        (-b - sp.sqrt(discriminant)) / (2*a)
    )

    steps = [
        f"Original equation: {sp.sstr(left)} = {sp.sstr(right)}",
        f"Standard form: {sp.sstr(expression)} = 0",
        f"Identify coefficients: a = {a}, b = {b}, c = {c}",
        f"Calculate discriminant: D = b² - 4ac = {discriminant}",
        "Apply the quadratic formula.",
        f"First solution: {x} = {solution_1}",
        f"Second solution: {x} = {solution_2}",
    ]

    return {
        "type": "quadratic",
        "steps": steps,
        "answer": {
            x: [solution_1, solution_2]
        },
        "discriminant": discriminant,
    }
def explain_cubic(equation, variable):
    """Generate steps for solving a cubic equation."""

    x = sp.Symbol(variable)

    if not isinstance(equation, str) or equation.count("=") != 1:
        raise ValueError("Enter a valid equation.")

    left, right = equation.split("=")

    expression = sp.expand(
        sp.sympify(left) - sp.sympify(right)
    )

    polynomial = sp.Poly(expression, x)

    if polynomial.degree() != 3:
        raise ValueError("This is not a cubic equation.")

    a, b, c, d = polynomial.all_coeffs()

    factorised = sp.factor(expression)
    solutions = sp.solve(expression, x)

    steps = [
        f"Original equation: {left} = {right}",
        f"Standard form: {sp.sstr(expression)} = 0",
        f"Identify coefficients: a={a}, b={b}, c={c}, d={d}",
        f"Factorise the polynomial: {sp.sstr(factorised)} = 0",
        f"Find the roots: {solutions}",
    ]

    for index, solution in enumerate(solutions, start=1):
        steps.append(f"Solution {index}: {x} = {solution}")

    return {
        "type": "cubic",
        "steps": steps,
        "answer": {x: solutions},
        "factorised": factorised,
    }
def explain_simultaneous(equations, variables):
    """Generate a solution summary for simultaneous equations."""

    if not isinstance(equations, (list, tuple)) or not equations:
        raise ValueError("Provide at least one equation.")

    if not isinstance(variables, (list, tuple)) or not variables:
        raise ValueError("Provide at least one variable.")

    symbols = tuple(sp.Symbol(variable) for variable in variables)
    expressions = []

    for equation in equations:
        if not isinstance(equation, str) or equation.count("=") != 1:
            raise ValueError("Every equation must contain exactly one '='.")

        left, right = equation.split("=")
        expressions.append(sp.sympify(left) - sp.sympify(right))

    solution = sp.solve(expressions, symbols, dict=True)

    if not solution:
        raise ValueError("The equations have no solution.")

    steps = [
        "Original simultaneous equations:",
        *equations,
        "Move all terms to the left-hand side:",
        *[f"{sp.sstr(expr)} = 0" for expr in expressions],
        "Solve the equations simultaneously:",
    ]

    for result in solution:
        for variable, value in result.items():
            steps.append(f"{variable} = {value}")

    return {
        "type": "simultaneous",
        "steps": steps,
        "answer": solution,
    }
