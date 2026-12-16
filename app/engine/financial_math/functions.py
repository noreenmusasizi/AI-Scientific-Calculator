def simple_interest(principal, annual_rate, time_years):
    """Calculate simple interest."""
    if principal < 0:
        raise ValueError("Principal cannot be negative.")

    if annual_rate < 0:
        raise ValueError("Interest rate cannot be negative.")

    if time_years < 0:
        raise ValueError("Time cannot be negative.")

    return (principal * annual_rate * time_years) / 100


def simple_interest_total(principal, annual_rate, time_years):
    """Calculate total amount using simple interest."""
    interest = simple_interest(principal, annual_rate, time_years)

    return principal + interest

def compound_interest(principal, annual_rate, time_years, compounds_per_year=1):
    """Calculate compound interest earned."""
    if principal < 0:
        raise ValueError("Principal cannot be negative.")

    if annual_rate < 0:
        raise ValueError("Interest rate cannot be negative.")

    if time_years < 0:
        raise ValueError("Time cannot be negative.")

    if compounds_per_year < 1 or not isinstance(compounds_per_year, int):
        raise ValueError("Compounding frequency must be a positive integer.")

    amount = principal * (
        1 + annual_rate / (100 * compounds_per_year)
    ) ** (compounds_per_year * time_years)

    return amount - principal


def compound_interest_total(principal, annual_rate, time_years, compounds_per_year=1):
    """Calculate the final amount after compound interest."""
    return principal + compound_interest(
        principal,
        annual_rate,
        time_years,
        compounds_per_year,
    )


def future_value(present_value, rate_per_period, periods):
    """Calculate future value using compound growth."""
    if present_value < 0:
        raise ValueError("Present value cannot be negative.")

    if rate_per_period <= -1:
        raise ValueError("Rate per period must be greater than -1.")

    if periods < 0:
        raise ValueError("Periods cannot be negative.")

    return present_value * (1 + rate_per_period) ** periods


def present_value(future_amount, rate_per_period, periods):
    """Calculate present value using compound discounting."""
    if future_amount < 0:
        raise ValueError("Future value cannot be negative.")

    if rate_per_period <= -1:
        raise ValueError("Rate per period must be greater than -1.")

    if periods < 0:
        raise ValueError("Periods cannot be negative.")

    return future_amount / (1 + rate_per_period) ** periods


def loan_payment(principal, rate_per_period, number_of_payments):
    """Calculate fixed periodic loan repayment."""
    if principal < 0:
        raise ValueError("Principal cannot be negative.")

    if rate_per_period < 0:
        raise ValueError("Interest rate cannot be negative.")

    if number_of_payments < 1:
        raise ValueError("Number of payments must be at least 1.")

    if rate_per_period == 0:
        return principal / number_of_payments

    factor = (1 + rate_per_period) ** number_of_payments

    return principal * (
        rate_per_period * factor
    ) / (factor - 1)


def total_loan_repayment(principal, rate_per_period, number_of_payments):
    """Calculate total amount repaid on a loan."""
    payment = loan_payment(
        principal,
        rate_per_period,
        number_of_payments,
    )

    return payment * number_of_payments


def total_loan_interest(principal, rate_per_period, number_of_payments):
    """Calculate total interest paid on a loan."""
    return total_loan_repayment(
        principal,
        rate_per_period,
        number_of_payments,
    ) - principal

def amortization_schedule(principal, rate_per_period, number_of_payments):
    """Generate a loan amortization schedule."""

    if principal < 0:
        raise ValueError("Principal cannot be negative.")

    if rate_per_period < 0:
        raise ValueError("Interest rate cannot be negative.")

    if number_of_payments < 1:
        raise ValueError("Number of payments must be at least 1.")

    payment = loan_payment(
        principal,
        rate_per_period,
        number_of_payments,
    )

    balance = principal
    schedule = []

    for period in range(1, number_of_payments + 1):
        interest = balance * rate_per_period
        principal_paid = payment - interest
        remaining_balance = balance - principal_paid

        if period == number_of_payments:
            remaining_balance = 0.0

        schedule.append({
            "payment_number": period,
            "payment": payment,
            "interest": interest,
            "principal_paid": principal_paid,
            "remaining_balance": remaining_balance,
        })

        balance = remaining_balance

    return schedule

def straight_line_depreciation(cost, salvage_value, useful_life):
    """Calculate annual straight-line depreciation."""

    if cost < 0:
        raise ValueError("Cost cannot be negative.")

    if salvage_value < 0 or salvage_value > cost:
        raise ValueError("Salvage value must be between zero and cost.")

    if useful_life < 1:
        raise ValueError("Useful life must be at least one year.")

    return (cost - salvage_value) / useful_life

def declining_balance_depreciation(cost, salvage_value, useful_life, rate):
    """Calculate annual declining-balance depreciation."""

    if cost < 0:
        raise ValueError("Cost cannot be negative.")

    if salvage_value < 0 or salvage_value > cost:
        raise ValueError("Salvage value must be between zero and cost.")

    if useful_life < 1:
        raise ValueError("Useful life must be at least one year.")

    if not 0 < rate <= 1:
        raise ValueError("Rate must be greater than zero and at most 1.")

    balance = cost
    schedule = []

    for year in range(1, useful_life + 1):
        depreciation = min(balance * rate, balance - salvage_value)
        balance -= depreciation

        schedule.append({
            "year": year,
            "depreciation": depreciation,
            "book_value": balance,
        })

    return schedule

def sum_of_years_digits_depreciation(cost, salvage_value, useful_life):
    """Calculate depreciation using the sum-of-years-digits method."""

    if cost < 0:
        raise ValueError("Cost cannot be negative.")

    if salvage_value < 0 or salvage_value > cost:
        raise ValueError("Salvage value must be between zero and cost.")

    if useful_life < 1 or not isinstance(useful_life, int):
        raise ValueError("Useful life must be a positive integer.")

    depreciable_amount = cost - salvage_value
    sum_of_years = useful_life * (useful_life + 1) / 2

    schedule = []

    for year in range(1, useful_life + 1):
        remaining_life = useful_life - year + 1

        depreciation = (
            depreciable_amount * remaining_life / sum_of_years
        )

        book_value = cost - sum(
            item["depreciation"] for item in schedule
        ) - depreciation

        schedule.append({
            "year": year,
            "depreciation": depreciation,
            "book_value": book_value,
        })

    return schedule

def calculate_profit(cost_price, selling_price):
    """Calculate profit when selling price exceeds cost price."""

    if cost_price < 0 or selling_price < 0:
        raise ValueError("Prices cannot be negative.")

    if selling_price < cost_price:
        raise ValueError("Selling price is below cost price; this is a loss.")

    return selling_price - cost_price


def calculate_loss(cost_price, selling_price):
    """Calculate loss when cost price exceeds selling price."""

    if cost_price < 0 or selling_price < 0:
        raise ValueError("Prices cannot be negative.")

    if selling_price > cost_price:
        raise ValueError("Selling price exceeds cost price; this is a profit.")

    return cost_price - selling_price


def profit_percentage(cost_price, selling_price):
    """Calculate profit as a percentage of cost price."""

    if cost_price <= 0:
        raise ValueError("Cost price must be greater than zero.")

    profit = calculate_profit(cost_price, selling_price)

    return (profit / cost_price) * 100


def loss_percentage(cost_price, selling_price):
    """Calculate loss as a percentage of cost price."""

    if cost_price <= 0:
        raise ValueError("Cost price must be greater than zero.")

    loss = calculate_loss(cost_price, selling_price)

    return (loss / cost_price) * 100


def calculate_discount(original_price, discount_rate):
    """Calculate the monetary discount amount."""

    if original_price < 0:
        raise ValueError("Original price cannot be negative.")

    if not 0 <= discount_rate <= 100:
        raise ValueError("Discount rate must be between 0 and 100.")

    return original_price * discount_rate / 100


def discounted_price(original_price, discount_rate):
    """Calculate the price after applying a discount."""

    discount = calculate_discount(original_price, discount_rate)

    return original_price - discount


def discount_percentage(original_price, discounted_amount):
    """Calculate discount percentage from original and reduced prices."""

    if original_price <= 0:
        raise ValueError("Original price must be greater than zero.")

    if not 0 <= discounted_amount <= original_price:
        raise ValueError("Discounted price must be between zero and original price.")

    return ((original_price - discounted_amount) / original_price) * 100


def original_price_from_discount(discounted_amount, discount_rate):
    """Recover original price from discounted price and discount rate."""

    if discounted_amount < 0:
        raise ValueError("Discounted price cannot be negative.")

    if not 0 <= discount_rate < 100:
        raise ValueError("Discount rate must be between 0 and less than 100.")

    return discounted_amount / (1 - discount_rate / 100)


import math


def effective_annual_rate(nominal_rate, compounds_per_year):
    """Convert nominal annual interest rate to effective annual rate."""

    if nominal_rate < 0:
        raise ValueError("Nominal rate cannot be negative.")

    if compounds_per_year < 1 or not isinstance(compounds_per_year, int):
        raise ValueError("Compounding frequency must be a positive integer.")

    return (
        (1 + nominal_rate / (100 * compounds_per_year))
        ** compounds_per_year - 1
    ) * 100


def nominal_annual_rate(effective_rate, compounds_per_year):
    """Convert effective annual rate to nominal annual rate."""

    if effective_rate < 0:
        raise ValueError("Effective rate cannot be negative.")

    if effective_rate <= -100:
        raise ValueError("Effective rate must be greater than -100%.")

    if compounds_per_year < 1 or not isinstance(compounds_per_year, int):
        raise ValueError("Compounding frequency must be a positive integer.")

    return compounds_per_year * (
        (1 + effective_rate / 100) ** (1 / compounds_per_year) - 1
    ) * 100


def continuous_compounding(principal, annual_rate, time_years):
    """Calculate interest earned with continuous compounding."""

    if principal < 0:
        raise ValueError("Principal cannot be negative.")

    if annual_rate < 0:
        raise ValueError("Annual rate cannot be negative.")

    if time_years < 0:
        raise ValueError("Time cannot be negative.")

    amount = principal * math.exp((annual_rate / 100) * time_years)

    return amount - principal


def continuous_future_value(principal, annual_rate, time_years):
    """Calculate future value with continuous compounding."""

    return principal + continuous_compounding(
        principal,
        annual_rate,
        time_years,
    )

def annuity_present_value(payment, rate_per_period, periods):
    """Calculate present value of an ordinary annuity."""

    if payment < 0:
        raise ValueError("Payment cannot be negative.")

    if rate_per_period < 0:
        raise ValueError("Rate cannot be negative.")

    if periods < 1 or not isinstance(periods, int):
        raise ValueError("Periods must be a positive integer.")

    if rate_per_period == 0:
        return payment * periods

    return payment * (
        1 - (1 + rate_per_period) ** (-periods)
    ) / rate_per_period


def annuity_future_value(payment, rate_per_period, periods):
    """Calculate future value of an ordinary annuity."""

    if payment < 0:
        raise ValueError("Payment cannot be negative.")

    if rate_per_period < 0:
        raise ValueError("Rate cannot be negative.")

    if periods < 1 or not isinstance(periods, int):
        raise ValueError("Periods must be a positive integer.")

    if rate_per_period == 0:
        return payment * periods

    return payment * (
        ((1 + rate_per_period) ** periods - 1)
        / rate_per_period
    )


def annuity_due_present_value(payment, rate_per_period, periods):
    """Calculate present value of an annuity due."""

    return annuity_present_value(
        payment, rate_per_period, periods
    ) * (1 + rate_per_period)


def annuity_due_future_value(payment, rate_per_period, periods):
    """Calculate future value of an annuity due."""

    return annuity_future_value(
        payment, rate_per_period, periods
    ) * (1 + rate_per_period)

def perpetuity_present_value(
    payment: float,
    rate_per_period: float,
) -> float:
    """Calculate the present value of an ordinary perpetuity."""

    if payment <= 0:
        raise ValueError("Payment must be greater than zero.")

    if rate_per_period <= 0:
        raise ValueError("Interest rate must be greater than zero.")

    return payment / rate_per_period

def growing_perpetuity_present_value(
    payment: float,
    rate_per_period: float,
    growth_rate: float,
) -> float:
    """Calculate the present value of a growing perpetuity."""

    if payment <= 0:
        raise ValueError("Payment must be greater than zero.")

    if rate_per_period <= growth_rate:
        raise ValueError("Interest rate must be greater than growth rate.")

    if growth_rate < 0:
        raise ValueError("Growth rate cannot be negative.")

    return payment / (rate_per_period - growth_rate)

def perpetuity_payment(
    present_value: float,
    rate_per_period: float,
) -> float:
    """Calculate the periodic payment from a perpetuity's present value."""

    if present_value <= 0:
        raise ValueError("Present value must be greater than zero.")

    if rate_per_period <= 0:
        raise ValueError("Interest rate must be greater than zero.")

    return present_value * rate_per_period

def break_even_quantity(
    fixed_costs: float,
    selling_price_per_unit: float,
    variable_cost_per_unit: float,
) -> float:
    """Calculate the number of units needed to break even."""

    if fixed_costs < 0:
        raise ValueError("Fixed costs cannot be negative.")

    if selling_price_per_unit <= variable_cost_per_unit:
        raise ValueError(
            "Selling price must be greater than variable cost per unit."
        )

    if variable_cost_per_unit < 0:
        raise ValueError("Variable cost cannot be negative.")

    return fixed_costs / (
        selling_price_per_unit - variable_cost_per_unit
    )

def break_even_revenue(
    fixed_costs: float,
    selling_price_per_unit: float,
    variable_cost_per_unit: float,
) -> float:
    """Calculate the revenue required to break even."""

    if fixed_costs < 0:
        raise ValueError("Fixed costs cannot be negative.")

    if selling_price_per_unit <= 0:
        raise ValueError("Selling price must be greater than zero.")

    if variable_cost_per_unit < 0:
        raise ValueError("Variable cost cannot be negative.")

    if selling_price_per_unit <= variable_cost_per_unit:
        raise ValueError(
            "Selling price must be greater than variable cost per unit."
        )

    contribution_margin_ratio = (
        selling_price_per_unit - variable_cost_per_unit
    ) / selling_price_per_unit

    return fixed_costs / contribution_margin_ratio
def profit_margin_percentage(
    cost_price: float,
    selling_price: float,
) -> float:
    """Calculate profit margin as a percentage of selling price."""

    if cost_price < 0:
        raise ValueError("Cost price cannot be negative.")

    if selling_price <= 0:
        raise ValueError("Selling price must be greater than zero.")

    if selling_price < cost_price:
        raise ValueError("Selling price cannot be less than cost price.")

    profit = selling_price - cost_price

    return (profit / selling_price) * 100

def markup_percentage(cost_price: float, selling_price: float) -> float:
    """Calculate markup percentage relative to cost price."""
    if cost_price <= 0:
        raise ValueError("Cost price must be greater than zero.")
    if selling_price < 0:
        raise ValueError("Selling price cannot be negative.")
    return ((selling_price - cost_price) / cost_price) * 100


def sales_tax_amount(price: float, tax_rate: float) -> float:
    """Calculate sales tax amount."""
    if price < 0 or tax_rate < 0:
        raise ValueError("Price and tax rate cannot be negative.")
    return price * tax_rate


def price_including_tax(price: float, tax_rate: float) -> float:
    """Calculate price including tax."""
    if price < 0 or tax_rate < 0:
        raise ValueError("Price and tax rate cannot be negative.")
    return price * (1 + tax_rate)


def price_excluding_tax(total_price: float, tax_rate: float) -> float:
    """Calculate price excluding tax."""
    if total_price < 0 or tax_rate < 0:
        raise ValueError("Price and tax rate cannot be negative.")
    return total_price / (1 + tax_rate)


def compound_annual_growth_rate(
    beginning_value: float,
    ending_value: float,
    number_of_years: int,
) -> float:
    """Calculate compound annual growth rate as a percentage."""
    if beginning_value <= 0 or ending_value <= 0:
        raise ValueError("Values must be greater than zero.")
    if (
        not isinstance(number_of_years, int)
        or isinstance(number_of_years, bool)
        or number_of_years <= 0
    ):
        raise ValueError("Years must be a positive integer.")

    return (
        (ending_value / beginning_value) ** (1 / number_of_years) - 1
    ) * 100


def rule_of_72(annual_rate_percentage: float) -> float:
    """Estimate investment doubling time using the Rule of 72."""
    if annual_rate_percentage <= 0:
        raise ValueError("Annual rate must be greater than zero.")
    return 72 / annual_rate_percentage
