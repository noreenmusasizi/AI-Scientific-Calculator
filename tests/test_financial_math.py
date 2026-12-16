import pytest
from app.engine.financial_math.functions import (
    present_value,
    future_value,
)
from app.engine.financial_math.functions import (
    compound_interest,
    compound_interest_total,
)
from app.engine.financial_math.functions import (
    simple_interest,
    simple_interest_total,
)


def test_simple_interest():
    assert simple_interest(10000, 5, 2) == 1000


def test_simple_interest_total():
    assert simple_interest_total(10000, 5, 2) == 11000


def test_simple_interest_zero_rate():
    assert simple_interest(10000, 0, 2) == 0


def test_simple_interest_zero_time():
    assert simple_interest(10000, 5, 0) == 0


def test_simple_interest_negative_principal():
    with pytest.raises(ValueError):
        simple_interest(-1000, 5, 2)


def test_simple_interest_negative_rate():
    with pytest.raises(ValueError):
        simple_interest(1000, -5, 2)


def test_simple_interest_negative_time():
    with pytest.raises(ValueError):
        simple_interest(1000, 5, -2)


def test_compound_interest():
    assert compound_interest(10000, 10, 2) == pytest.approx(2100)


def test_compound_interest_total():
    assert compound_interest_total(10000, 10, 2) == pytest.approx(12100)


def test_compound_interest_monthly():
    assert compound_interest(10000, 12, 1, 12) == pytest.approx(1268.25, abs=0.01)


def test_compound_interest_zero_rate():
    assert compound_interest(10000, 0, 2) == 0


def test_compound_interest_zero_time():
    assert compound_interest(10000, 10, 0) == 0


def test_compound_interest_negative_principal():
    with pytest.raises(ValueError):
        compound_interest(-1000, 10, 2)


def test_compound_interest_negative_rate():
    with pytest.raises(ValueError):
        compound_interest(1000, -10, 2)


def test_compound_interest_negative_time():
    with pytest.raises(ValueError):
        compound_interest(1000, 10, -2)


def test_compound_interest_invalid_frequency():
    with pytest.raises(ValueError):
        compound_interest(1000, 10, 2, 0)


def test_future_value():
    assert future_value(10000, 0.10, 2) == pytest.approx(12100)


def test_present_value():
    assert present_value(12100, 0.10, 2) == pytest.approx(10000)


def test_future_value_zero_rate():
    assert future_value(10000, 0, 2) == 10000


def test_present_value_zero_rate():
    assert present_value(10000, 0, 2) == 10000


def test_future_value_zero_periods():
    assert future_value(10000, 0.10, 0) == 10000


def test_present_value_zero_periods():
    assert present_value(10000, 0.10, 0) == 10000


def test_future_value_negative_rate():
    with pytest.raises(ValueError):
        future_value(10000, -1, 2)


def test_present_value_negative_rate():
    with pytest.raises(ValueError):
        present_value(10000, -1, 2)


def test_future_value_negative_periods():
    with pytest.raises(ValueError):
        future_value(10000, 0.10, -2)


def test_present_value_negative_periods():
    with pytest.raises(ValueError):
        present_value(10000, 0.10, -2)

from app.engine.financial_math.functions import (
    loan_payment,
    total_loan_repayment,
    total_loan_interest,
)


def test_loan_payment():
    assert round(loan_payment(10000, 0.01, 12), 2) == 888.49


def test_total_loan_repayment():
    assert round(total_loan_repayment(10000, 0.01, 12), 2) == 10661.85


def test_total_loan_interest():
    assert round(total_loan_interest(10000, 0.01, 12), 2) == 661.85


def test_loan_payment_zero_interest():
    assert loan_payment(12000, 0, 12) == 1000


def test_loan_payment_rejects_negative_principal():
    import pytest

    with pytest.raises(ValueError):
        loan_payment(-10000, 0.01, 12)


def test_loan_payment_rejects_negative_rate():
    import pytest

    with pytest.raises(ValueError):
        loan_payment(10000, -0.01, 12)


def test_loan_payment_rejects_zero_payments():
    import pytest

    with pytest.raises(ValueError):
        loan_payment(10000, 0.01, 0)

from app.engine.financial_math.functions import amortization_schedule


def test_amortization_schedule_length():
    schedule = amortization_schedule(10000, 0.01, 12)
    assert len(schedule) == 12


def test_amortization_schedule_first_payment():
    schedule = amortization_schedule(10000, 0.01, 12)

    assert schedule[0]["payment_number"] == 1
    assert round(schedule[0]["interest"], 2) == 100.00
    assert round(schedule[0]["principal_paid"], 2) == 788.49


def test_amortization_schedule_final_balance():
    schedule = amortization_schedule(10000, 0.01, 12)

    assert schedule[-1]["remaining_balance"] == 0.0


def test_amortization_schedule_payment_numbers():
    schedule = amortization_schedule(10000, 0.01, 12)

    assert schedule[0]["payment_number"] == 1
    assert schedule[-1]["payment_number"] == 12


def test_amortization_schedule_rejects_negative_principal():
    import pytest

    with pytest.raises(ValueError):
        amortization_schedule(-10000, 0.01, 12)


def test_amortization_schedule_rejects_negative_rate():
    import pytest

    with pytest.raises(ValueError):
        amortization_schedule(10000, -0.01, 12)


def test_amortization_schedule_rejects_zero_payments():
    import pytest

    with pytest.raises(ValueError):
        amortization_schedule(10000, 0.01, 0)

from app.engine.financial_math.functions import straight_line_depreciation


def test_straight_line_depreciation():
    assert straight_line_depreciation(10000, 1000, 5) == 1800


def test_straight_line_depreciation_zero_salvage():
    assert straight_line_depreciation(10000, 0, 5) == 2000


def test_straight_line_depreciation_equal_cost_and_salvage():
    assert straight_line_depreciation(10000, 10000, 5) == 0


def test_straight_line_depreciation_rejects_negative_cost():
    import pytest

    with pytest.raises(ValueError):
        straight_line_depreciation(-10000, 1000, 5)


def test_straight_line_depreciation_rejects_invalid_salvage():
    import pytest

    with pytest.raises(ValueError):
        straight_line_depreciation(10000, 12000, 5)


def test_straight_line_depreciation_rejects_zero_useful_life():
    import pytest

    with pytest.raises(ValueError):
        straight_line_depreciation(10000, 1000, 0)

from app.engine.financial_math.functions import declining_balance_depreciation


def test_declining_balance_depreciation():
    schedule = declining_balance_depreciation(10000, 1000, 5, 0.20)

    assert round(schedule[0]["depreciation"], 2) == 2000
    assert round(schedule[0]["book_value"], 2) == 8000


def test_declining_balance_schedule_length():
    schedule = declining_balance_depreciation(10000, 1000, 5, 0.20)

    assert len(schedule) == 5


def test_declining_balance_respects_salvage_value():
    schedule = declining_balance_depreciation(10000, 9000, 5, 0.50)

    assert schedule[-1]["book_value"] >= 9000


def test_declining_balance_rejects_negative_cost():
    import pytest

    with pytest.raises(ValueError):
        declining_balance_depreciation(-10000, 1000, 5, 0.20)


def test_declining_balance_rejects_invalid_salvage():
    import pytest

    with pytest.raises(ValueError):
        declining_balance_depreciation(10000, 12000, 5, 0.20)


def test_declining_balance_rejects_zero_useful_life():
    import pytest

    with pytest.raises(ValueError):
        declining_balance_depreciation(10000, 1000, 0, 0.20)


def test_declining_balance_rejects_invalid_rate():
    import pytest

    with pytest.raises(ValueError):
        declining_balance_depreciation(10000, 1000, 5, 0)


from app.engine.financial_math.functions import sum_of_years_digits_depreciation


def test_sum_of_years_digits_depreciation():
    schedule = sum_of_years_digits_depreciation(10000, 1000, 5)

    assert round(schedule[0]["depreciation"], 2) == 3000
    assert round(schedule[1]["depreciation"], 2) == 2400


def test_sum_of_years_digits_schedule_length():
    schedule = sum_of_years_digits_depreciation(10000, 1000, 5)

    assert len(schedule) == 5


def test_sum_of_years_digits_final_book_value():
    schedule = sum_of_years_digits_depreciation(10000, 1000, 5)

    assert round(schedule[-1]["book_value"], 2) == 1000


def test_sum_of_years_digits_rejects_negative_cost():
    import pytest

    with pytest.raises(ValueError):
        sum_of_years_digits_depreciation(-10000, 1000, 5)


def test_sum_of_years_digits_rejects_invalid_salvage():
    import pytest

    with pytest.raises(ValueError):
        sum_of_years_digits_depreciation(10000, 12000, 5)


def test_sum_of_years_digits_rejects_zero_useful_life():
    import pytest

    with pytest.raises(ValueError):
        sum_of_years_digits_depreciation(10000, 1000, 0)

from app.engine.financial_math.functions import (
    calculate_profit,
    calculate_loss,
    profit_percentage,
    loss_percentage,
)


def test_calculate_profit():
    assert calculate_profit(5000, 7000) == 2000


def test_calculate_loss():
    assert calculate_loss(7000, 5000) == 2000


def test_profit_percentage():
    assert profit_percentage(5000, 6000) == 20


def test_loss_percentage():
    assert loss_percentage(5000, 4000) == 20


def test_profit_rejects_negative_prices():
    import pytest

    with pytest.raises(ValueError):
        calculate_profit(-5000, 7000)


def test_loss_rejects_negative_prices():
    import pytest

    with pytest.raises(ValueError):
        calculate_loss(7000, -5000)


def test_profit_percentage_rejects_zero_cost():
    import pytest

    with pytest.raises(ValueError):
        profit_percentage(0, 5000)


def test_loss_percentage_rejects_zero_cost():
    import pytest

    with pytest.raises(ValueError):
        loss_percentage(0, 5000)


def test_profit_rejects_selling_price_below_cost():
    import pytest

    with pytest.raises(ValueError):
        calculate_profit(7000, 5000)


def test_loss_rejects_selling_price_above_cost():
    import pytest

    with pytest.raises(ValueError):
        calculate_loss(5000, 7000)

from app.engine.financial_math.functions import (
    calculate_discount,
    discounted_price,
    discount_percentage,
    original_price_from_discount,
)


def test_calculate_discount():
    assert calculate_discount(10000, 20) == 2000


def test_discounted_price():
    assert discounted_price(10000, 20) == 8000


def test_discount_percentage():
    assert discount_percentage(10000, 8000) == 20


def test_original_price_from_discount():
    assert original_price_from_discount(8000, 20) == 10000


def test_calculate_discount_rejects_invalid_rate():
    import pytest

    with pytest.raises(ValueError):
        calculate_discount(10000, 120)


def test_discounted_price_zero_discount():
    assert discounted_price(10000, 0) == 10000


def test_original_price_rejects_full_discount():
    import pytest

    with pytest.raises(ValueError):
        original_price_from_discount(0, 100)


def test_discount_percentage_rejects_zero_original_price():
    import pytest

    with pytest.raises(ValueError):
        discount_percentage(0, 0)

from app.engine.financial_math.functions import (
    effective_annual_rate,
    nominal_annual_rate,
    continuous_compounding,
    continuous_future_value,
)


def test_effective_annual_rate():
    assert round(effective_annual_rate(12, 12), 4) == 12.6825


def test_nominal_annual_rate():
    assert round(nominal_annual_rate(12.6825, 12), 3) == 12.0


def test_continuous_compounding():
    assert round(continuous_compounding(10000, 5, 2), 2) == 1051.71


def test_continuous_future_value():
    assert round(continuous_future_value(10000, 5, 2), 2) == 11051.71


def test_effective_rate_rejects_negative_rate():
    import pytest

    with pytest.raises(ValueError):
        effective_annual_rate(-5, 12)


def test_nominal_rate_rejects_zero_frequency():
    import pytest

    with pytest.raises(ValueError):
        nominal_annual_rate(12, 0)


def test_continuous_compounding_rejects_negative_principal():
    import pytest

    with pytest.raises(ValueError):
        continuous_compounding(-10000, 5, 2)


def test_continuous_compounding_rejects_negative_time():
    import pytest

    with pytest.raises(ValueError):
        continuous_compounding(10000, 5, -2)

from app.engine.financial_math.functions import (
    annuity_present_value,
    annuity_future_value,
    annuity_due_present_value,
    annuity_due_future_value,
)


def test_annuity_present_value():
    assert round(annuity_present_value(1000, 0.05, 10), 2) == 7721.73


def test_annuity_future_value():
    assert round(annuity_future_value(1000, 0.05, 10), 2) == 12577.89


def test_annuity_due_present_value():
    assert round(annuity_due_present_value(1000, 0.05, 10), 2) == 8107.82


def test_annuity_due_future_value():
    assert round(annuity_due_future_value(1000, 0.05, 10), 2) == 13206.79


def test_annuity_present_value_zero_rate():
    assert annuity_present_value(1000, 0, 10) == 10000


def test_annuity_future_value_zero_rate():
    assert annuity_future_value(1000, 0, 10) == 10000


def test_annuity_rejects_negative_payment():
    import pytest

    with pytest.raises(ValueError):
        annuity_present_value(-1000, 0.05, 10)


def test_annuity_rejects_negative_rate():
    import pytest

    with pytest.raises(ValueError):
        annuity_future_value(1000, -0.05, 10)


def test_annuity_rejects_zero_periods():
    import pytest

    with pytest.raises(ValueError):
        annuity_present_value(1000, 0.05, 0)

from app.engine.financial_math.functions import perpetuity_present_value


def test_perpetuity_present_value():
    assert perpetuity_present_value(1000, 0.05) == 20000


def test_perpetuity_present_value_higher_rate():
    assert perpetuity_present_value(1000, 0.10) == 10000


def test_perpetuity_present_value_rejects_zero_rate():
    import pytest

    with pytest.raises(ValueError):
        perpetuity_present_value(1000, 0)


def test_perpetuity_present_value_rejects_negative_payment():
    import pytest

    with pytest.raises(ValueError):
        perpetuity_present_value(-1000, 0.05)

from app.engine.financial_math.functions import growing_perpetuity_present_value


def test_growing_perpetuity_present_value():
    assert growing_perpetuity_present_value(1000, 0.10, 0.05) == 20000


def test_growing_perpetuity_zero_growth():
    assert growing_perpetuity_present_value(1000, 0.10, 0) == 10000


def test_growing_perpetuity_rejects_equal_rates():
    import pytest

    with pytest.raises(ValueError):
        growing_perpetuity_present_value(1000, 0.05, 0.05)


def test_growing_perpetuity_rejects_negative_growth():
    import pytest

    with pytest.raises(ValueError):
        growing_perpetuity_present_value(1000, 0.10, -0.02)

from app.engine.financial_math.functions import perpetuity_payment


def test_perpetuity_payment():
    assert perpetuity_payment(20000, 0.05) == 1000


def test_perpetuity_payment_higher_rate():
    assert perpetuity_payment(20000, 0.10) == 2000


def test_perpetuity_payment_rejects_zero_rate():
    import pytest

    with pytest.raises(ValueError):
        perpetuity_payment(20000, 0)


def test_perpetuity_payment_rejects_negative_present_value():
    import pytest

    with pytest.raises(ValueError):
        perpetuity_payment(-20000, 0.05)

from app.engine.financial_math.functions import break_even_quantity


def test_break_even_quantity():
    assert break_even_quantity(10000, 50, 30) == 500


def test_break_even_quantity_zero_fixed_costs():
    assert break_even_quantity(0, 50, 30) == 0


def test_break_even_quantity_rejects_equal_prices():
    import pytest

    with pytest.raises(ValueError):
        break_even_quantity(10000, 30, 30)


def test_break_even_quantity_rejects_negative_variable_cost():
    import pytest

    with pytest.raises(ValueError):
        break_even_quantity(10000, 50, -10)

from app.engine.financial_math.functions import break_even_revenue


def test_break_even_revenue():
    assert break_even_revenue(10000, 50, 30) == 25000


def test_break_even_revenue_zero_fixed_costs():
    assert break_even_revenue(0, 50, 30) == 0


def test_break_even_revenue_rejects_equal_prices():
    import pytest

    with pytest.raises(ValueError):
        break_even_revenue(10000, 30, 30)


def test_break_even_revenue_rejects_negative_variable_cost():
    import pytest

    with pytest.raises(ValueError):
        break_even_revenue(10000, 50, -10)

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


from app.engine.financial_math.functions import profit_margin_percentage


def test_profit_margin_percentage():
    assert profit_margin_percentage(80, 100) == 20


def test_profit_margin_percentage_zero_profit():
    assert profit_margin_percentage(100, 100) == 0


def test_profit_margin_percentage_rejects_negative_cost():
    import pytest

    with pytest.raises(ValueError):
        profit_margin_percentage(-10, 100)


def test_profit_margin_percentage_rejects_zero_selling_price():
    import pytest

    with pytest.raises(ValueError):
        profit_margin_percentage(0, 0)

def markup_percentage(
    cost_price: float,
    selling_price: float,
) -> float:
    """Calculate markup percentage relative to cost price."""

    if cost_price <= 0:
        raise ValueError("Cost price must be greater than zero.")

    if selling_price < 0:
        raise ValueError("Selling price cannot be negative.")

    return ((selling_price - cost_price) / cost_price) * 100


def sales_tax_amount(
    price: float,
    tax_rate: float,
) -> float:
    """Calculate the sales tax amount."""

    if price < 0:
        raise ValueError("Price cannot be negative.")

    if tax_rate < 0:
        raise ValueError("Tax rate cannot be negative.")

    return price * tax_rate


def price_including_tax(
    price: float,
    tax_rate: float,
) -> float:
    """Calculate the final price after adding tax."""

    if price < 0:
        raise ValueError("Price cannot be negative.")

    if tax_rate < 0:
        raise ValueError("Tax rate cannot be negative.")

    return price * (1 + tax_rate)


def price_excluding_tax(
    total_price: float,
    tax_rate: float,
) -> float:
    """Calculate the original price before tax."""

    if total_price < 0:
        raise ValueError("Total price cannot be negative.")

    if tax_rate < 0:
        raise ValueError("Tax rate cannot be negative.")

    return total_price / (1 + tax_rate)


def compound_annual_growth_rate(
    beginning_value: float,
    ending_value: float,
    number_of_years: int,
) -> float:
    """Calculate compound annual growth rate as a percentage."""

    if beginning_value <= 0:
        raise ValueError("Beginning value must be greater than zero.")

    if ending_value <= 0:
        raise ValueError("Ending value must be greater than zero.")

    if (
        not isinstance(number_of_years, int)
        or isinstance(number_of_years, bool)
        or number_of_years <= 0
    ):
        raise ValueError("Number of years must be a positive integer.")

    return (
        (ending_value / beginning_value) ** (1 / number_of_years) - 1
    ) * 100


def rule_of_72(annual_rate_percentage: float) -> float:
    """Estimate doubling time using the Rule of 72."""

    if annual_rate_percentage <= 0:
        raise ValueError("Annual interest rate must be greater than zero.")

    return 72 / annual_rate_percentage

import pytest

from app.engine.financial_math.functions import (
    profit_margin_percentage,
    markup_percentage,
    sales_tax_amount,
    price_including_tax,
    price_excluding_tax,
    compound_annual_growth_rate,
    rule_of_72,
)


# PROFIT MARGIN TESTS

def test_profit_margin_percentage():
    assert profit_margin_percentage(80, 100) == 20


def test_profit_margin_percentage_zero_profit():
    assert profit_margin_percentage(100, 100) == 0


def test_profit_margin_percentage_rejects_negative_cost():
    with pytest.raises(ValueError):
        profit_margin_percentage(-10, 100)


def test_profit_margin_percentage_rejects_zero_selling_price():
    with pytest.raises(ValueError):
        profit_margin_percentage(0, 0)


# MARKUP TESTS

def test_markup_percentage():
    assert markup_percentage(100, 150) == 50


def test_markup_percentage_zero_markup():
    assert markup_percentage(100, 100) == 0


def test_markup_percentage_allows_negative_markup():
    assert markup_percentage(100, 80) == -20


def test_markup_percentage_rejects_zero_cost():
    with pytest.raises(ValueError):
        markup_percentage(0, 100)


# SALES TAX TESTS

def test_sales_tax_amount():
    assert sales_tax_amount(1000, 0.18) == 180


def test_sales_tax_amount_zero_rate():
    assert sales_tax_amount(1000, 0) == 0


def test_sales_tax_amount_rejects_negative_price():
    with pytest.raises(ValueError):
        sales_tax_amount(-100, 0.18)


def test_sales_tax_amount_rejects_negative_rate():
    with pytest.raises(ValueError):
        sales_tax_amount(100, -0.18)


# PRICE INCLUDING TAX TESTS

def test_price_including_tax():
    assert price_including_tax(1000, 0.18) == 1180


def test_price_including_tax_zero_rate():
    assert price_including_tax(1000, 0) == 1000


def test_price_including_tax_rejects_negative_price():
    with pytest.raises(ValueError):
        price_including_tax(-100, 0.18)


def test_price_including_tax_rejects_negative_rate():
    with pytest.raises(ValueError):
        price_including_tax(100, -0.18)


# PRICE EXCLUDING TAX TESTS

def test_price_excluding_tax():
    assert round(price_excluding_tax(1180, 0.18), 2) == 1000


def test_price_excluding_tax_zero_rate():
    assert price_excluding_tax(1000, 0) == 1000


def test_price_excluding_tax_rejects_negative_price():
    with pytest.raises(ValueError):
        price_excluding_tax(-100, 0.18)


def test_price_excluding_tax_rejects_negative_rate():
    with pytest.raises(ValueError):
        price_excluding_tax(100, -0.18)


# CAGR TESTS

def test_compound_annual_growth_rate():
    assert round(
        compound_annual_growth_rate(100, 121, 2), 2
    ) == 10


def test_compound_annual_growth_rate_zero_growth():
    assert compound_annual_growth_rate(100, 100, 2) == 0


def test_compound_annual_growth_rate_rejects_zero_beginning_value():
    with pytest.raises(ValueError):
        compound_annual_growth_rate(0, 121, 2)


def test_compound_annual_growth_rate_rejects_invalid_years():
    with pytest.raises(ValueError):
        compound_annual_growth_rate(100, 121, 0)


# RULE OF 72 TESTS

def test_rule_of_72():
    assert rule_of_72(6) == 12


def test_rule_of_72_higher_rate():
    assert rule_of_72(8) == 9


def test_rule_of_72_rejects_zero_rate():
    with pytest.raises(ValueError):
        rule_of_72(0)


def test_rule_of_72_rejects_negative_rate():
    with pytest.raises(ValueError):
        rule_of_72(-5)
