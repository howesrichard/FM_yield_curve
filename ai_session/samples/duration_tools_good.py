"""Macaulay duration of a bond.

Written by the course team for this exercise. This version passes the three tests
in output/test_duration.py.
"""


def macaulay_duration(bond):
    """Return the Macaulay duration of a Bond, in years.

    This is the average time of the bond's future cash flows, each weighted
    by its present value, discounting at the bond's own yield.
    """
    rate_per_period = bond.ytm / bond.frequency
    total_value = 0.0
    value_times_time = 0.0
    for maturity, amount in bond.get_cash_flows():
        if maturity > 0:
            periods = maturity * bond.frequency
            value = amount / (1 + rate_per_period) ** periods
            total_value += value
            value_times_time += value * maturity
    return value_times_time / total_value
