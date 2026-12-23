"""Tests for rate_tools.py. Run with: python3 -m pytest

The expected values are the ones worked through in notebooks 1 and 2.
"""

import math

import pytest

import rate_tools


def test_bill_price():
    # The worked example in the ASX pricing guide: $1,000,000, 90 days, 5.00%
    assert round(rate_tools.bill_price(1_000_000, 0.05, 90), 2) == 987821.38
    assert rate_tools.bill_price(500_000, 0.0522, 180) == pytest.approx(487451.79, abs=0.005)
    assert rate_tools.bill_price(100, 0.0494, 90) == pytest.approx(98.7966, abs=1e-4)
    with pytest.raises(ValueError, match="days"):
        rate_tools.bill_price(100, 0.05, 0)
    with pytest.raises(ValueError, match="face_value"):
        rate_tools.bill_price(-100, 0.05, 90)


def test_bill_yield():
    assert rate_tools.bill_yield(100, 98.80, 90) == pytest.approx(0.049258, abs=1e-6)
    price = rate_tools.bill_price(100, 0.0494, 90)
    assert rate_tools.bill_yield(100, price, 90) == pytest.approx(0.0494)
    with pytest.raises(ValueError, match="days"):
        rate_tools.bill_yield(100, 99, -1)
    with pytest.raises(ValueError, match="price"):
        rate_tools.bill_yield(100, 0, 90)


def test_effective_annual_rate():
    frequencies = [1, 2, 4, 12, 365]
    rates = [rate_tools.effective_annual_rate(0.048, frequency) for frequency in frequencies]
    assert rates == pytest.approx([0.048000, 0.048576, 0.048871, 0.049070, 0.049167], abs=5e-7)
    assert rate_tools.effective_annual_rate(0.0475, 12) == pytest.approx(0.048548, abs=5e-7)
    for bad_frequency in (0, -2, 2.5):
        with pytest.raises(ValueError, match="frequency"):
            rate_tools.effective_annual_rate(0.048, bad_frequency)


def test_to_continuous():
    assert rate_tools.to_continuous(0.05, 1) == pytest.approx(0.048790, abs=5e-7)
    assert rate_tools.to_continuous(0.04465, 2) == pytest.approx(0.044159, abs=5e-7)
    with pytest.raises(ValueError, match="frequency"):
        rate_tools.to_continuous(0.05, 0)
    with pytest.raises(ValueError, match="too negative"):
        rate_tools.to_continuous(-2.5, 2)


def test_from_continuous():
    assert rate_tools.from_continuous(0.045, 2) == pytest.approx(0.045510, abs=5e-7)
    there_and_back = rate_tools.from_continuous(rate_tools.to_continuous(0.04465, 2), 2)
    assert math.isclose(there_and_back, 0.04465)
    with pytest.raises(ValueError, match="frequency"):
        rate_tools.from_continuous(0.05, -1)


def test_convert_frequency():
    quarterly = rate_tools.convert_frequency(0.04465, 2, 4)
    assert quarterly == pytest.approx(0.044404, abs=5e-7)
    assert math.isclose(rate_tools.convert_frequency(quarterly, 4, 2), 0.04465)
    assert rate_tools.convert_frequency(0.05, 2, 2) == pytest.approx(0.05)


def test_simple_to_continuous():
    assert rate_tools.simple_to_continuous(0.0494, 90 / 365) == pytest.approx(0.049102, abs=5e-7)
    with pytest.raises(ValueError, match="years"):
        rate_tools.simple_to_continuous(0.05, 0)


def test_discount_factor():
    assert rate_tools.discount_factor(0.05, 2) == pytest.approx(0.904837, abs=5e-7)
    assert rate_tools.discount_factor(0.05, 0) == 1.0
    # A bill's discount factor is price / face value, whatever basis its yield is quoted on
    continuous = rate_tools.simple_to_continuous(0.0494, 90 / 365)
    assert rate_tools.discount_factor(continuous, 90 / 365) == pytest.approx(0.987966, abs=5e-7)


def test_accumulation_factor():
    assert rate_tools.accumulation_factor(0.05, 2) == pytest.approx(1.105171, abs=5e-7)
    product = rate_tools.discount_factor(0.05, 2) * rate_tools.accumulation_factor(0.05, 2)
    assert math.isclose(product, 1.0)


def test_forward_rate():
    discount_factor_2 = rate_tools.discount_factor(0.045, 2)
    discount_factor_5 = rate_tools.discount_factor(0.050, 5)
    forward = rate_tools.forward_rate(discount_factor_2, discount_factor_5, 2, 5)
    assert forward == pytest.approx((0.05 * 5 - 0.045 * 2) / 3)
    assert forward == pytest.approx(0.053333, abs=5e-7)
    discount_factor_3 = rate_tools.discount_factor(0.047, 3)
    forward_3_to_5 = rate_tools.forward_rate(discount_factor_3, discount_factor_5, 3, 5)
    assert forward_3_to_5 == pytest.approx(0.0545)
    with pytest.raises(ValueError, match="later than start"):
        rate_tools.forward_rate(0.95, 0.90, 2, 2)
    with pytest.raises(ValueError, match="positive"):
        rate_tools.forward_rate(0.95, 0.0, 1, 2)
