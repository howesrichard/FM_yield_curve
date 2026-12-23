"""Interest-rate arithmetic written in notebooks 1 and 2 of FM_yield_curve.

Every function takes rates as decimals per year (0.05 is 5%) and time in
years, except the two bank bill functions, which take a number of days.

Three compounding bases appear in this module:

- simple interest on an actual/365 basis (Australian bank bills);
- compounding a whole number of times a year (bonds, term deposits);
- continuous compounding (the zero rates on this week's curve).

Import it from a notebook in the same folder with:

    import rate_tools
    price = rate_tools.bill_price(1_000_000, 0.05, 90)
"""

import math


def _check_frequency(frequency):
    """Raise ValueError unless frequency is a positive whole number."""
    if frequency <= 0 or frequency != round(frequency):
        raise ValueError(
            f"frequency must be a positive whole number of periods a year, got {frequency}"
        )


def bill_price(face_value, ytm, days):
    """Price a bank bill from its yield, using simple interest on actual/365.

    price = face_value / (1 + ytm * days / 365)

    Parameters
    ----------
    face_value : amount repaid at maturity, in currency, e.g. 1_000_000
    ytm : yield to maturity, a simple interest rate as a decimal, e.g. 0.05
    days : days from today to maturity, e.g. 90

    Returns
    -------
    The price paid today, in the same currency as the face value.
    Raises ValueError if days or face_value is not positive.
    """
    if days <= 0:
        raise ValueError(f"days must be positive, got {days}")
    if face_value <= 0:
        raise ValueError(f"face_value must be positive, got {face_value}")
    return face_value / (1 + ytm * days / 365)


def bill_yield(face_value, price, days):
    """Find a bank bill's yield from its price (simple interest, actual/365).

    ytm = (face_value / price - 1) * 365 / days

    Parameters
    ----------
    face_value : amount repaid at maturity, in currency
    price : price paid today, in the same currency
    days : days from today to maturity

    Returns
    -------
    The yield to maturity as a decimal per year. This undoes bill_price.
    Raises ValueError if days or price is not positive.
    """
    if days <= 0:
        raise ValueError(f"days must be positive, got {days}")
    if price <= 0:
        raise ValueError(f"price must be positive, got {price}")
    return (face_value / price - 1) * 365 / days


def effective_annual_rate(rate, frequency):
    """Return the effective annual rate (EAR) of a rate compounded several times a year.

    EAR = (1 + rate / frequency) ** frequency - 1

    Parameters
    ----------
    rate : quoted rate as a decimal per year, e.g. 0.048
    frequency : compounding periods per year, a positive whole number, e.g. 12

    Returns
    -------
    The annually compounded rate that earns the same over one year, as a decimal.
    Raises ValueError if frequency is not a positive whole number.
    """
    _check_frequency(frequency)
    return (1 + rate / frequency) ** frequency - 1


def to_continuous(rate, frequency):
    """Convert a rate compounded `frequency` times a year to a continuous rate.

    continuous = frequency * log(1 + rate / frequency)

    Parameters
    ----------
    rate : rate as a decimal per year, compounded `frequency` times a year
    frequency : compounding periods per year, a positive whole number

    Returns
    -------
    The continuously compounded rate that gives the same growth, as a decimal.
    Raises ValueError if frequency is not a positive whole number, or if the
    rate is so negative that 1 + rate / frequency is not positive.
    """
    _check_frequency(frequency)
    if 1 + rate / frequency <= 0:
        raise ValueError(f"rate {rate} is too negative to convert at frequency {frequency}")
    return frequency * math.log(1 + rate / frequency)


def from_continuous(rate, frequency):
    """Convert a continuous rate to a rate compounded `frequency` times a year.

    compounded = frequency * (exp(rate / frequency) - 1)

    Parameters
    ----------
    rate : continuously compounded rate as a decimal per year
    frequency : compounding periods per year, a positive whole number

    Returns
    -------
    The rate compounded `frequency` times a year that gives the same growth.
    This undoes to_continuous. Raises ValueError if frequency is not a
    positive whole number.
    """
    _check_frequency(frequency)
    return frequency * (math.exp(rate / frequency) - 1)


def convert_frequency(rate, from_frequency, to_frequency):
    """Convert a rate from one compounding frequency to another.

    The rate is converted to a continuous rate and then to the new frequency.

    Parameters
    ----------
    rate : rate as a decimal per year, compounded `from_frequency` times a year
    from_frequency : compounding periods per year of the rate you have
    to_frequency : compounding periods per year of the rate you want

    Returns
    -------
    The equivalent rate compounded `to_frequency` times a year, as a decimal.
    """
    return from_continuous(to_continuous(rate, from_frequency), to_frequency)


def simple_to_continuous(rate, years):
    """Convert a simple interest rate over a term to a continuous rate for that term.

    continuous = log(1 + rate * years) / years

    Parameters
    ----------
    rate : simple interest rate as a decimal per year, e.g. a bank bill yield
    years : the term the rate applies to, in years, e.g. 90 / 365

    Returns
    -------
    The continuously compounded zero rate for the same term, as a decimal.
    Raises ValueError if years is not positive.
    """
    if years <= 0:
        raise ValueError(f"years must be positive, got {years}")
    return math.log(1 + rate * years) / years


def discount_factor(zero_rate, years):
    """Return the value today of 1 paid in `years` years.

    discount factor = exp(-zero_rate * years)

    Parameters
    ----------
    zero_rate : continuously compounded zero rate as a decimal per year
    years : time from today to the payment, in years

    Returns
    -------
    The discount factor, a number (1.0 when years is 0).
    """
    return math.exp(-zero_rate * years)


def accumulation_factor(zero_rate, years):
    """Return the value in `years` years of 1 invested today.

    accumulation factor = exp(zero_rate * years) = 1 / discount factor

    Parameters
    ----------
    zero_rate : continuously compounded zero rate as a decimal per year
    years : time from today, in years

    Returns
    -------
    The accumulation factor, a number. Older code in this repository calls
    it AtMat (amount at maturity).
    """
    return math.exp(zero_rate * years)


def forward_rate(discount_factor_start, discount_factor_end, start, end):
    """Return the continuous forward rate between two future dates.

    forward = log(discount_factor_start / discount_factor_end) / (end - start)

    Parameters
    ----------
    discount_factor_start : discount factor to the start date
    discount_factor_end : discount factor to the end date
    start : start date, in years from today
    end : end date, in years from today; must be later than start

    Returns
    -------
    The continuously compounded rate between start and end that today's
    discount factors imply, as a decimal per year. It is not a forecast.
    Raises ValueError if end is not later than start, or if a discount
    factor is not positive.
    """
    if end <= start:
        raise ValueError(f"end must be later than start, got start {start} and end {end}")
    if discount_factor_start <= 0 or discount_factor_end <= 0:
        raise ValueError("discount factors must be positive")
    return math.log(discount_factor_start / discount_factor_end) / (end - start)
