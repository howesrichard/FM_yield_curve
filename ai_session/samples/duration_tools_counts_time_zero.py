"""Macaulay duration of a bond.

Written by the course team for this exercise. It contains one deliberate fault, of a
kind that assistants make. Do not use it for anything else.
"""


def macaulay_duration(bond):
    """Return the Macaulay duration of a bond in years."""
    rate_per_period = bond.ytm / bond.frequency
    total_value = 0.0
    value_times_time = 0.0
    for maturity, amount in bond.get_cash_flows():
        periods = maturity * bond.frequency
        value = amount / (1 + rate_per_period) ** periods
        total_value += value
        value_times_time += value * maturity
    return value_times_time / total_value
