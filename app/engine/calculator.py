import re
from app.engine.trigonometry import functions as trig
from app.engine.history import CalculatorHistory
from app.engine.memory.functions import CalculatorMemory
from app.engine.physical_constants import functions as physical_constants
from app.engine.constants import functions as constants
from app.engine.number_formatting import functions as number_formatting
from app.engine.unit_conversion import functions as unit_conversion
from app.engine.financial_math import functions as financial_math
from app.engine.sequences import functions as sequences
from app.engine.number_theory import functions as number_theory
from app.engine.probability import functions as probability
from app.engine.combinatorics import functions as combinatorics
from app.engine.matrices import functions as matrices
from app.engine.vectors import functions as vectors
from app.engine.base_n import functions as base_n
from app.engine.complex_numbers import functions as complex_numbers
from app.engine.solution_steps import functions as solution_steps
from app.engine.display.formatter import CalculatorDisplay
from app.engine.algebra import functions as algebra
from app.engine.calculus import functions as calculus
from app.engine.equations import functions as equations
from app.engine.statistics import functions as statistics
from app.engine.fractions import functions as fractions
from app.engine.percentages import functions as percentages
from app.engine.parser import parse_expression
from app.engine.modes import modes
from app.engine.reset import reset
from app.engine.keyboard import CalculatorKeyboard
from app.engine.history import CalculatorHistory


class CalculatorEngine:
    """Central interface for the calculator's mathematical operations."""

    def __init__(self):
        self.history = CalculatorHistory()
        self.keyboard = CalculatorKeyboard(self.history)
        self.display = CalculatorDisplay(modes)
        self.memory = CalculatorMemory()

        self.operations = {
            # Trigonometry
            "sin": trig.sin,
            "cos": trig.cos,
            "tan": trig.tan,
            "sec": trig.sec,
            "csc": trig.csc,
            "cot": trig.cot,
            "asin": trig.asin,
            "acos": trig.acos,
            "atan": trig.atan,
            "asec": trig.asec,
            "acsc": trig.acsc,
            "acot": trig.acot,
            "sinh": trig.sinh,
            "cosh": trig.cosh,
            "tanh": trig.tanh,
            "asinh": trig.asinh,
            "acosh": trig.acosh,
            "atanh": trig.atanh,
            "trig": trig.calculate_trig,
            "explain_linear": solution_steps.explain_linear,
            "explain_quadratic": solution_steps.explain_quadratic,
            "explain_cubic": solution_steps.explain_cubic,
            "explain_simultaneous": solution_steps.explain_simultaneous,


            # Mathematical constants
            "get_constant": constants.get_constant,
            "constant_value": constants.constant_value,
            "list_constants": constants.list_constants,

"get_physical_constant": physical_constants.get_constant,
"get_physical_constant_info": physical_constants.get_constant_info,
"list_physical_constants": physical_constants.list_constants,
"physical_constant_value": physical_constants.constant_value,

# NUMBER FORMATTING
"round_to_decimal_places": number_formatting.round_to_decimal_places,
"round_significant_figures": number_formatting.round_significant_figures,
"format_fixed": number_formatting.format_fixed,
"format_scientific": number_formatting.format_scientific,
"format_engineering": number_formatting.format_engineering,
"format_normal": number_formatting.format_normal,
"format_number": number_formatting.format_number,
"remove_trailing_zeros": number_formatting.remove_trailing_zeros,

            # Probability and random functions
            "random_integer": probability.random_integer,
            "random_decimal": probability.random_decimal,
            "random_choice": probability.random_choice,
            "random_sample": probability.random_sample,
            "binomial_probability": probability.binomial_probability,
            "binomial_distribution": probability.binomial_distribution,
            "normal_pdf": probability.normal_pdf,
            "normal_cdf": probability.normal_cdf,


            # UNIT CONVERSIONS
            "convert_units": unit_conversion.convert_units,
            "convert_temperature": unit_conversion.convert_temperature,

            "length_conversion": unit_conversion.length_conversion,
            "mass_conversion": unit_conversion.mass_conversion,
            "area_conversion": unit_conversion.area_conversion,
            "volume_conversion": unit_conversion.volume_conversion,
            "time_conversion": unit_conversion.time_conversion,
            "speed_conversion": unit_conversion.speed_conversion,
            "pressure_conversion": unit_conversion.pressure_conversion,
            "energy_conversion": unit_conversion.energy_conversion,
            "power_conversion": unit_conversion.power_conversion,
            "data_conversion": unit_conversion.data_conversion,
            "angle_conversion": unit_conversion.angle_conversion,

            # Algebra
            "simplify": algebra.simplify_expression,
            "expand": algebra.expand_expression,
            "factor": algebra.factor_expression,
            "solve": algebra.solve_equation,
            "differentiate": algebra.differentiate_expression,
            "integrate": algebra.integrate_expression,

            # Combinatorics operations
            "factorial": combinatorics.factorial,
            "double_factorial": combinatorics.double_factorial,
            "permutations": combinatorics.permutations,
            "combinations": combinatorics.combinations,
            "multinomial": combinatorics.multinomial,

# Number theory
"gcd": number_theory.gcd,
"lcm": number_theory.lcm,
"is_prime": number_theory.is_prime,
"prime_factorization": number_theory.prime_factorization,
"modular_add": number_theory.modular_add,
"modular_subtract": number_theory.modular_subtract,
"modular_multiply": number_theory.modular_multiply,
"modular_power": number_theory.modular_power,
"remainder": number_theory.remainder,
"divisors": number_theory.divisors,
"are_coprime": number_theory.are_coprime,


# Sequences and series
"arithmetic_nth_term": sequences.arithmetic_nth_term,
"arithmetic_sum": sequences.arithmetic_sum,
"arithmetic_common_difference": sequences.arithmetic_common_difference,

"geometric_nth_term": sequences.geometric_nth_term,
"geometric_sum": sequences.geometric_sum,
"geometric_common_ratio": sequences.geometric_common_ratio,

"fibonacci_sequence": sequences.fibonacci_sequence,
"fibonacci_nth_term": sequences.fibonacci_nth_term,

"harmonic_sequence": sequences.harmonic_sequence,
"harmonic_nth_term": sequences.harmonic_nth_term,
"harmonic_sum": sequences.harmonic_sum,

"sum_integers": sequences.sum_integers,
"sum_squares": sequences.sum_squares,
"sum_cubes": sequences.sum_cubes,
"symbolic_summation": sequences.symbolic_summation,

"infinite_geometric_sum": sequences.infinite_geometric_sum,
           # Complex number operations
           "create_complex": complex_numbers.create_complex,
           "add_complex": complex_numbers.add_complex,
           "subtract_complex": complex_numbers.subtract_complex,
           "multiply_complex": complex_numbers.multiply_complex,
           "divide_complex": complex_numbers.divide_complex,
           "conjugate": complex_numbers.conjugate,
           "modulus": complex_numbers.modulus,
           "argument": complex_numbers.argument,
           "real_part": complex_numbers.real_part,
           "imaginary_part": complex_numbers.imaginary_part,
           "complex_power": complex_numbers.complex_power,
           "complex_root": complex_numbers.complex_root,
           "rectangular_to_polar": complex_numbers.rectangular_to_polar,
           "polar_to_rectangular": complex_numbers.polar_to_rectangular,


            # Matrix operations
            "create_matrix": matrices.create_matrix,
            "add_matrices": matrices.add_matrices,
            "subtract_matrices": matrices.subtract_matrices,
            "multiply_matrices": matrices.multiply_matrices,
            "scalar_multiply_matrix": matrices.scalar_multiply,
            "transpose_matrix": matrices.transpose_matrix,
            "determinant": matrices.determinant,
            "inverse_matrix": matrices.inverse_matrix,
            "matrix_trace": matrices.matrix_trace,
            "matrix_rank": matrices.matrix_rank,
            "identity_matrix": matrices.identity_matrix,
            "matrix_power": matrices.matrix_power,
            "solve_linear_system": matrices.solve_linear_system,
            "eigenvalues": matrices.eigenvalues,
            "eigenvectors": matrices.eigenvectors,
            # Equation Solving
           "solve_linear": equations.solve_linear,
           "solve_quadratic": equations.solve_quadratic,
           "solve_cubic": equations.solve_cubic,
           "solve_polynomial": equations.solve_polynomial,
           "solve_simultaneous": equations.solve_simultaneous,
           "numerical_solution": equations.numerical_solution,
           "classify_equation": equations.classify_equation,

           # BASE-N operations
           "convert_number": base_n.convert_number,
           "base_add": base_n.add,
           "base_subtract": base_n.subtract,
           "base_multiply": base_n.multiply,
           "base_divide": base_n.divide,
           "bitwise_and": base_n.bitwise_and,
           "bitwise_or": base_n.bitwise_or,
           "bitwise_xor": base_n.bitwise_xor,
           "bitwise_not": base_n.bitwise_not,
           "left_shift": base_n.left_shift,
           "right_shift": base_n.right_shift,

            # Calculus
            "limit": calculus.calculate_limit,
            "definite_integral": calculus.definite_integral,
            "partial_derivative": calculus.partial_derivative,
            "second_derivative": calculus.second_derivative,

            # Statistics
            "mean": statistics.calculate_mean,
            "median": statistics.calculate_median,
            "mode": statistics.calculate_mode,
            "variance": statistics.calculate_variance,
            "standard_deviation": statistics.calculate_standard_deviation,
            "range": statistics.calculate_range,

            # Fractions
            "simplify_fraction": fractions.simplify_fraction,
            "add_fractions": fractions.add_fractions,
            "subtract_fractions": fractions.subtract_fractions,
            "multiply_fractions": fractions.multiply_fractions,
            "divide_fractions": fractions.divide_fractions,
            "fraction_to_decimal": fractions.fraction_to_decimal,
            "decimal_to_fraction": fractions.decimal_to_fraction,
            "improper_to_mixed": fractions.improper_to_mixed,
            "mixed_to_improper": fractions.mixed_to_improper,

            # FINANCIAL MATHEMATICS
            "simple_interest": financial_math.simple_interest,
            "simple_interest_total": financial_math.simple_interest_total,

            "compound_interest": financial_math.compound_interest,
            "compound_interest_total": financial_math.compound_interest_total,

            "future_value": financial_math.future_value,
            "present_value": financial_math.present_value,

            "loan_payment": financial_math.loan_payment,
            "total_loan_repayment": financial_math.total_loan_repayment,
            "total_loan_interest": financial_math.total_loan_interest,

            "amortization_schedule": financial_math.amortization_schedule,

            "straight_line_depreciation": financial_math.straight_line_depreciation,
            "declining_balance_depreciation": financial_math.declining_balance_depreciation,
            "sum_of_years_digits_depreciation": financial_math.sum_of_years_digits_depreciation,

            "calculate_profit": financial_math.calculate_profit,
            "calculate_loss": financial_math.calculate_loss,
            "profit_percentage": financial_math.profit_percentage,
            "loss_percentage": financial_math.loss_percentage,
            "profit_margin_percentage": financial_math.profit_margin_percentage,
            "markup_percentage": financial_math.markup_percentage,

            "calculate_discount": financial_math.calculate_discount,
            "discounted_price": financial_math.discounted_price,
            "discount_percentage": financial_math.discount_percentage,
            "original_price_from_discount": financial_math.original_price_from_discount,

            "effective_annual_rate": financial_math.effective_annual_rate,
            "nominal_annual_rate": financial_math.nominal_annual_rate,
            "continuous_compounding": financial_math.continuous_compounding,
            "continuous_future_value": financial_math.continuous_future_value,

            "annuity_present_value": financial_math.annuity_present_value,
            "annuity_future_value": financial_math.annuity_future_value,
            "annuity_due_present_value": financial_math.annuity_due_present_value,
            "annuity_due_future_value": financial_math.annuity_due_future_value,

            "perpetuity_present_value": financial_math.perpetuity_present_value,
            "growing_perpetuity_present_value": financial_math.growing_perpetuity_present_value,
            "perpetuity_payment": financial_math.perpetuity_payment,

            "break_even_quantity": financial_math.break_even_quantity,
            "break_even_revenue": financial_math.break_even_revenue,

            "sales_tax_amount": financial_math.sales_tax_amount,
            "price_including_tax": financial_math.price_including_tax,
            "price_excluding_tax": financial_math.price_excluding_tax,

            "compound_annual_growth_rate": financial_math.compound_annual_growth_rate,
            "rule_of_72": financial_math.rule_of_72,

            # Vector operations
            "create_vector": vectors.create_vector,
            "add_vectors": vectors.add_vectors,
            "subtract_vectors": vectors.subtract_vectors,
            "scalar_multiply_vector": vectors.scalar_multiply,
            "dot_product": vectors.dot_product,
            "cross_product": vectors.cross_product,
            "vector_magnitude": vectors.magnitude,
            "unit_vector": vectors.unit_vector,
            "angle_between_vectors": vectors.angle_between,
            "vector_components": vectors.vector_components,
            "normalize_vector": vectors.normalize_vector,

            # Percentages
            "calculate_percentage": percentages.calculate_percentage,
            "find_percentage": percentages.find_percentage,
            "percentage_increase": percentages.percentage_increase,
            "percentage_decrease": percentages.percentage_decrease,
            "reverse_percentage": percentages.reverse_percentage,
        }


    def execute(self, operation, *args, **kwargs):
        if operation not in self.operations:
            raise ValueError(f"Unsupported operation: {operation}")

        angle_functions = {
            "sin", "cos", "tan",
            "sec", "csc", "cot",
            "asin", "acos", "atan",
            "asec", "acsc", "acot",
        }

        if operation in angle_functions:
            if len(args) != 1 or kwargs:
                raise TypeError(f"{operation} requires exactly one argument.")

            expression = f"{operation}({args[0]})"
            return parse_expression(expression, modes.angle_mode)

        if operation == "trig":
            if len(args) < 2:
                raise TypeError("trig requires a function and an angle.")

            if len(args) == 2 and "mode" not in kwargs:
                kwargs["mode"] = modes.angle_mode

        return self.operations[operation](*args, **kwargs)

    def evaluate(self, expression):
        variables = self.memory.get_all()

        last_answer = self.get_last_answer()

        if re.search(r"\bAns\b", expression) and last_answer is None:
            raise ValueError("Ans is not available. Perform a calculation first.")

        if last_answer is not None:
            variables["Ans"] = last_answer

        return parse_expression(
            expression,
            modes.angle_mode,
            variables=variables,
        )

    def submit_expression(self, expression=None):
        """Evaluate expressions and handle variable assignment."""

        if expression is None:
            expression = self.keyboard.get_expression()

        if not expression.strip():
            raise ValueError("Expression cannot be empty.")

        assignment = re.fullmatch(
            r"\s*([A-FXYM])\s*=(?!=)\s*(.+)\s*",
            expression,
            re.IGNORECASE,
        )

        if assignment:
            register = assignment.group(1).upper()
            value_expression = assignment.group(2)

            result = self.evaluate(value_expression)
            self.store_memory(register, result)

            return result

        result = self.evaluate(expression)
        self.history.add_calculation(expression, result)

        return result


    def format_result(self, result):
        """Format a result using the selected display settings."""
        return self.display.format_result(result)

    def set_display_mode(self, mode):
        """Change the result display format."""
        modes.set_display_mode(mode)

    def set_decimal_places(self, places):
        """Set the number of decimal places."""
        modes.set_decimal_places(places)

    def get_history(self):
        return self.history.get_history()

    def get_last_answer(self):
        return self.history.get_last_answer()

    def previous_calculation(self):
        """Retrieve the previous calculation."""
        return self.history.get_previous()

    def next_calculation(self):
        """Retrieve the next calculation."""
        return self.history.get_next()

    def get_modes(self):
        return modes.get_settings()

    # Calculator memory operations

    def store_memory(self, register, value):
        """Store a value in a memory register."""
        return self.memory.store(register, value)

    def recall_memory(self, register):
        """Recall a value from a memory register."""
        return self.memory.recall(register)

    def add_memory(self, value, register="M"):
        """Add a value to a memory register."""
        return self.memory.add(value, register)

    def subtract_memory(self, value, register="M"):
        """Subtract a value from a memory register."""
        return self.memory.subtract(value, register)

    def clear_memory(self, register):
        """Clear one memory register."""
        return self.memory.clear(register)

    def clear_all_memory(self):
        """Clear all memory registers."""
        return self.memory.clear_all()

    def get_memory(self):
        """Return all memory registers."""
        return self.memory.get_all()

    def set_angle_mode(self, mode):
        modes.set_angle_mode(mode)

    def reset_settings(self):
        modes.reset_settings()

    def clear(self):
        reset.clear_expression()
        self.keyboard.clear()

    def reset_session(self):
        reset.reset_session()
        self.history.clear_history()
        self.keyboard.clear()

    def factory_reset(self, confirmation=False):
        reset.factory_reset(modes, confirmation)
        self.history.clear_history()
        self.keyboard.clear()


calculator = CalculatorEngine()
