"""Tests for curve_classes_and_functions.py. Run with: python3 -m pytest"""

import math

import pytest

from curve_classes_and_functions import YieldCurve, ZeroCurve, exp_interp
from instrument_classes import Bank_bill, Bond, CashFlows, Portfolio


def make_demo_curve():
    """The curve used in 1_adding_a_zero_curve.ipynb."""
    curve = ZeroCurve()
    curve.add_zero_rate(0.5, 0.0125)
    curve.add_zero_rate(1, 0.015)
    curve.add_zero_rate(2, 0.025)
    curve.add_zero_rate(3, 0.035)
    curve.add_zero_rate(4, 0.045)
    return curve


def make_demo_instruments():
    """The four instruments of the portfolio in 1_adding_a_zero_curve.ipynb."""
    bill_1 = Bank_bill(face_value=100, maturity=0.25, ytm=0.06)
    bond_1 = Bond(face_value=100, maturity=1, coupon=0.05, frequency=2, ytm=0.05)
    bill_2 = Bank_bill(face_value=100, maturity=0.5, ytm=0.07)
    bond_2 = Bond(face_value=1000, maturity=2, coupon=0.08, frequency=4, ytm=0.04)
    for instrument in (bill_1, bond_1, bill_2, bond_2):
        instrument.set_cash_flows()
    return bill_1, bond_1, bill_2, bond_2


def make_bootstrap_portfolio(bills_first=True):
    """The portfolio bootstrapped in 2_curve_enhancement_bootstrap.ipynb."""
    bill_1 = Bank_bill(face_value=100, maturity=0.25, ytm=0.05)
    bill_2 = Bank_bill(face_value=100, maturity=0.5, ytm=0.06)
    bond_1 = Bond(face_value=100, maturity=1, coupon=0.06, frequency=2, ytm=0.07)
    bond_2 = Bond(face_value=100, maturity=2, coupon=0.08, frequency=1, ytm=0.09)
    for instrument in (bill_1, bill_2, bond_1, bond_2):
        instrument.set_cash_flows()
    portfolio = Portfolio()
    if bills_first:
        portfolio.add_bank_bill(bill_1)
        portfolio.add_bank_bill(bill_2)
        portfolio.add_bond(bond_1)
        portfolio.add_bond(bond_2)
    else:
        portfolio.add_bond(bond_2)
        portfolio.add_bond(bond_1)
        portfolio.add_bank_bill(bill_2)
        portfolio.add_bank_bill(bill_1)
    portfolio.set_cash_flows()
    return portfolio


# ---------------------------------------------------------------- ZeroCurve

def test_discount_factor_today_is_one():
    assert ZeroCurve().get_discount_factor(0) == 1
    assert make_demo_curve().get_discount_factor(0) == 1
    assert make_demo_curve().get_AtMat(0) == 1


def test_node_values():
    curve = make_demo_curve()
    assert curve.get_discount_factor(1) == pytest.approx(math.exp(-0.015))
    assert curve.get_zero_rate(3) == pytest.approx(0.035)
    assert curve.get_AtMat(2) == pytest.approx(math.exp(0.05))


def test_interpolation_between_nodes():
    curve = make_demo_curve()
    assert curve.get_zero_rate(2.5) == pytest.approx(0.031)
    assert curve.get_zero_rate(1.5) == pytest.approx(0.0216667, abs=1e-7)
    assert curve.get_discount_factor(1.5) == pytest.approx(0.968022, abs=1e-6)
    assert curve.get_AtMat(1.5) == pytest.approx(1 / curve.get_discount_factor(1.5))


def test_zero_rate_is_flat_below_the_first_node():
    curve = make_demo_curve()
    assert curve.get_discount_factor(0.25) == pytest.approx(math.exp(-0.0125 * 0.25))
    assert curve.get_discount_factor(0.25) < 1
    assert curve.get_zero_rate(0.25) == pytest.approx(0.0125)
    assert curve.get_zero_rate(0) == pytest.approx(0.0125)


def test_beyond_the_last_node_raises():
    curve = make_demo_curve()
    with pytest.raises(ValueError, match="outside the curve"):
        curve.get_discount_factor(5)
    with pytest.raises(ValueError, match="outside the curve"):
        curve.get_zero_rate(4.01)
    with pytest.raises(ValueError):
        curve.get_discount_factor(-1)


def test_empty_curve_gives_clear_errors():
    curve = ZeroCurve()
    with pytest.raises(ValueError):
        curve.get_discount_factor(1)
    with pytest.raises(ValueError):
        curve.get_zero_rate(0)


def test_nodes_added_out_of_order_are_sorted():
    curve = ZeroCurve()
    curve.add_zero_rate(2, 0.04)
    curve.add_zero_rate(1, 0.03)
    curve.add_zero_rate(3, 0.05)
    assert curve.maturities == [0, 1, 2, 3]
    assert curve.zero_rates == pytest.approx([0.03, 0.03, 0.04, 0.05])
    # Log-linear in the discount factor between the 1-year and 2-year nodes
    expected = math.sqrt(math.exp(-0.03) * math.exp(-0.08))
    assert curve.get_discount_factor(1.5) == pytest.approx(expected)
    assert curve.get_discount_factor(1.5) == pytest.approx(0.946485, abs=1e-6)


def test_adding_a_maturity_again_replaces_the_node():
    curve = ZeroCurve()
    curve.add_zero_rate(1, 0.03)
    curve.add_zero_rate(1, 0.04)
    assert curve.maturities == [0, 1]
    assert curve.get_zero_rate(1) == pytest.approx(0.04)
    assert curve.get_zero_rate(0) == pytest.approx(0.04)


def test_time_zero_node_can_be_restated_but_not_moved():
    curve = ZeroCurve()
    curve.add_zero_rate(0, 0)
    curve.add_discount_factor(0, 1)
    assert curve.maturities == [0]
    with pytest.raises(ValueError):
        curve.add_discount_factor(0, 0.99)


def test_zero_rate_and_discount_factor_nodes_agree():
    curve = ZeroCurve()
    curve.add_zero_rate(1, 0.05)
    curve.add_discount_factor(2, math.exp(-0.06 * 2))
    assert curve.get_discount_factor(1) == pytest.approx(math.exp(-0.05))
    assert curve.get_zero_rate(2) == pytest.approx(0.06)


def test_getters_return_plain_floats():
    curve = make_demo_curve()
    for maturity in (0, 0.25, 1, 1.5, 4):
        assert type(curve.get_discount_factor(maturity)) is float
        assert type(curve.get_AtMat(maturity)) is float
        assert type(curve.get_zero_rate(maturity)) is float


def test_exp_interp_checks_its_inputs():
    assert exp_interp([1, 3], [0.96, 0.85], 2) == pytest.approx(math.sqrt(0.96 * 0.85))
    assert exp_interp([1, 3], [0.96, 0.85], 1) == pytest.approx(0.96)
    assert exp_interp([1, 3], [0.96, 0.85], 3) == pytest.approx(0.85)
    with pytest.raises(ValueError, match="outside"):
        exp_interp([1, 3], [0.96, 0.85], 0.5)
    with pytest.raises(ValueError, match="outside"):
        exp_interp([1, 3], [0.96, 0.85], 4)
    with pytest.raises(ValueError, match="sorted"):
        exp_interp([2, 1, 3], [0.92, 0.97, 0.86], 1.5)
    with pytest.raises(ValueError):
        exp_interp([1], [0.96], 1)


# ---------------------------------------------------------------------- npv

def test_npv_of_simple_cash_flows():
    cash_flows = CashFlows()
    cash_flows.add_cash_flow(1, 1000)
    cash_flows.add_cash_flow(2.5, 1500)
    assert make_demo_curve().npv(cash_flows) == pytest.approx(2373.2525, abs=1e-4)


def test_npv_counts_every_cash_flow_on_a_repeated_date():
    curve = ZeroCurve()
    curve.add_zero_rate(1, 0.05)
    cash_flows = CashFlows()
    cash_flows.add_cash_flow(1, 100)
    cash_flows.add_cash_flow(1, 50)
    assert curve.npv(cash_flows) == pytest.approx(150 * math.exp(-0.05))


def test_instrument_npvs_on_the_demo_curve():
    curve = make_demo_curve()
    bill_1, bond_1, bill_2, bond_2 = make_demo_instruments()
    assert curve.npv(bill_1) == pytest.approx(1.1658, abs=1e-4)
    assert curve.npv(bond_1) == pytest.approx(3.4584, abs=1e-4)
    assert curve.npv(bill_2) == pytest.approx(2.7586, abs=1e-4)
    assert curve.npv(bond_2) == pytest.approx(31.1239, abs=1e-4)


def test_portfolio_npv_equals_sum_of_instrument_npvs():
    curve = make_demo_curve()
    bill_1, bond_1, bill_2, bond_2 = make_demo_instruments()
    portfolio = Portfolio()
    portfolio.add_bond(bond_2)
    portfolio.add_bond(bond_1)
    portfolio.add_bank_bill(bill_2)
    portfolio.add_bank_bill(bill_1)
    portfolio.set_cash_flows()
    sum_of_parts = sum(curve.npv(instrument) for instrument in (bill_1, bond_1, bill_2, bond_2))
    assert curve.npv(portfolio) == pytest.approx(sum_of_parts)
    assert curve.npv(portfolio) == pytest.approx(38.5067, abs=1e-4)


# ---------------------------------------------------------------- bootstrap

def test_bootstrap_discount_factors():
    curve = YieldCurve()
    curve.set_constituent_portfolio(make_bootstrap_portfolio())
    curve.bootstrap()
    maturities, discount_factors = curve.get_zero_curve()
    assert maturities == [0, 0.25, 0.5, 1, 2]
    expected = [1.0, 0.987654, 0.970874, 0.933374, 0.840499]
    assert discount_factors == pytest.approx(expected, abs=1e-6)
    zero_rates = [curve.get_zero_rate(maturity) for maturity in (0.25, 0.5, 1, 2)]
    assert zero_rates == pytest.approx([0.04969, 0.05912, 0.06895, 0.08688], abs=1e-5)


@pytest.mark.parametrize("bills_first", [True, False])
def test_bootstrap_reprices_every_input_to_zero(bills_first):
    portfolio = make_bootstrap_portfolio(bills_first)
    curve = YieldCurve()
    curve.set_constituent_portfolio(portfolio)
    curve.bootstrap()
    for instrument in portfolio.get_bank_bills() + portfolio.get_bonds():
        assert curve.npv(instrument) == pytest.approx(0, abs=1e-10)
    assert curve.npv(portfolio) == pytest.approx(0, abs=1e-10)


def test_bootstrap_does_not_depend_on_the_order_instruments_were_added():
    in_order = YieldCurve()
    in_order.set_constituent_portfolio(make_bootstrap_portfolio(bills_first=True))
    in_order.bootstrap()
    reversed_order = YieldCurve()
    reversed_order.set_constituent_portfolio(make_bootstrap_portfolio(bills_first=False))
    reversed_order.bootstrap()
    assert reversed_order.maturities == in_order.maturities
    assert reversed_order.discount_factors == pytest.approx(in_order.discount_factors)
    for maturity in (0.1, 0.4, 0.75, 1.5):
        expected = in_order.get_discount_factor(maturity)
        assert reversed_order.get_discount_factor(maturity) == pytest.approx(expected)


def test_bootstrap_twice_gives_the_same_curve():
    curve = YieldCurve()
    curve.set_constituent_portfolio(make_bootstrap_portfolio())
    curve.bootstrap()
    first = list(curve.discount_factors)
    curve.bootstrap()
    assert curve.maturities == [0, 0.25, 0.5, 1, 2]
    assert curve.discount_factors == pytest.approx(first)


def test_bootstrap_with_an_18_month_bond():
    portfolio = make_bootstrap_portfolio()
    bond = Bond(face_value=100, maturity=1.5, coupon=0.07, frequency=2, ytm=0.08)
    bond.set_cash_flows()
    portfolio.add_bond(bond)
    curve = YieldCurve()
    curve.set_constituent_portfolio(portfolio)
    curve.bootstrap()
    assert curve.maturities == [0, 0.25, 0.5, 1, 1.5, 2]
    for instrument in portfolio.get_bank_bills() + portfolio.get_bonds():
        assert curve.npv(instrument) == pytest.approx(0, abs=1e-10)


def test_bootstrap_names_the_uncovered_cash_flow_date():
    bill = Bank_bill(face_value=100, maturity=0.5, ytm=0.05)
    bond = Bond(face_value=100, maturity=2, coupon=0.06, frequency=2, ytm=0.06)
    bond.set_cash_flows()
    portfolio = Portfolio()
    portfolio.add_bank_bill(bill)
    portfolio.add_bond(bond)
    curve = YieldCurve()
    curve.set_constituent_portfolio(portfolio)
    with pytest.raises(ValueError, match="cash flow at 1.0 years is beyond the last curve node"):
        curve.bootstrap()


def test_bootstrap_rejects_two_instruments_with_one_maturity():
    bill = Bank_bill(face_value=100, maturity=1, ytm=0.05)
    bond = Bond(face_value=100, maturity=1, coupon=0.06, frequency=1, ytm=0.06)
    bond.set_cash_flows()
    portfolio = Portfolio()
    portfolio.add_bank_bill(bill)
    portfolio.add_bond(bond)
    curve = YieldCurve()
    curve.set_constituent_portfolio(portfolio)
    with pytest.raises(ValueError, match="two instruments mature at 1 years"):
        curve.bootstrap()


def test_bootstrap_without_a_portfolio_or_cash_flows_gives_clear_errors():
    curve = YieldCurve()
    with pytest.raises(ValueError, match="set_constituent_portfolio"):
        curve.bootstrap()
    portfolio = Portfolio()
    portfolio.add_bond(Bond(face_value=100, maturity=1, coupon=0.06, frequency=1, ytm=0.06))
    curve.set_constituent_portfolio(portfolio)
    with pytest.raises(ValueError, match="set_cash_flows"):
        curve.bootstrap()
