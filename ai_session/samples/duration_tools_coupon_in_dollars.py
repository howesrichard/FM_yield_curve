"""Macaulay duration of a bond.

Written by the course team for this exercise. It contains one deliberate fault, of a
kind that assistants make. Do not use it for anything else.
"""


def macaulay_duration(bond):
    """Return the Macaulay duration of a bond in years."""
    coupon_payment = bond.coupon / bond.frequency
    number_of_payments = round(bond.maturity * bond.frequency)
    rate_per_period = bond.ytm / bond.frequency
    total_value = 0.0
    value_times_time = 0.0
    for period in range(1, number_of_payments + 1):
        amount = coupon_payment
        if period == number_of_payments:
            amount += bond.face_value
        value = amount / (1 + rate_per_period) ** period
        total_value += value
        value_times_time += value * period / bond.frequency
    return value_times_time / total_value
