"""Tests for curve_classes_and_functions.py. Run with: python3 -m pytest

The older tests use the class name Bank_bill (the original name) and call
set_cash_flows() by hand, as code written for earlier versions does. The newer
tests, lower down in each section, use the preferred name BankBill.
"""

import math
import os

import numpy as np
import pytest

from curve_classes_and_functions import YieldCurve, ZeroCurve, exp_interp
from curve_classes_and_functions import curve_duration, dv01, zero_curve_from_csv
from instrument_classes import Bank_bill, BankBill, Bond, CashFlows, Portfolio

DATA_FOLDER = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data")


def make_teaching_curve():
    """The illustrative curve used in notebooks 2 and 5."""
    curve = ZeroCurve()
    for maturity, zero_rate in zip([0.5, 1, 2, 3, 5], [0.040, 0.042, 0.045, 0.047, 0.050]):
        curve.add_zero_rate(maturity, zero_rate)
    return curve


def make_demo_curve():
    """A steeper curve, used by the older tests."""
    curve = ZeroCurve()
    curve.add_zero_rate(0.5, 0.0125)
    curve.add_zero_rate(1, 0.015)
    curve.add_zero_rate(2, 0.025)
    curve.add_zero_rate(3, 0.035)
    curve.add_zero_rate(4, 0.045)
    return curve


def make_demo_instruments():
    """Four instruments used by the older tests."""
    bill_1 = Bank_bill(face_value=100, maturity=0.25, ytm=0.06)
    bond_1 = Bond(face_value=100, maturity=1, coupon=0.05, frequency=2, ytm=0.05)
    bill_2 = Bank_bill(face_value=100, maturity=0.5, ytm=0.07)
    bond_2 = Bond(face_value=1000, maturity=2, coupon=0.08, frequency=4, ytm=0.04)
    for instrument in (bill_1, bond_1, bill_2, bond_2):
        instrument.set_cash_flows()
    return bill_1, bond_1, bill_2, bond_2


def make_bootstrap_portfolio(bills_first=True):
    """Two bills and two bonds (exercise 2 of notebook 6)."""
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


def test_exp_interp_rejects_a_value_that_is_not_positive():
    with pytest.raises(ValueError, match="positive"):
        exp_interp([1, 2], [0.97, 0.0], 1.5)
    with pytest.raises(ValueError):
        exp_interp([1, 2, 3], [0.97, 0.93], 1.5)


def test_exp_interp_accepts_a_list_or_array():
    xs = [1, 2, 3]
    ys = [0.97, 0.93, 0.88]
    expected = [exp_interp(xs, ys, 1.5), exp_interp(xs, ys, 2.5)]
    from_list = exp_interp(xs, ys, [1.5, 2.5])
    from_array = exp_interp(xs, ys, np.array([1.5, 2.5]))
    assert isinstance(from_list, np.ndarray)
    assert isinstance(from_array, np.ndarray)
    assert from_list.shape == (2,)
    assert list(from_list) == pytest.approx(expected)
    assert list(from_array) == pytest.approx(expected)
    assert type(exp_interp(xs, ys, np.float64(1.5))) is float
    with pytest.raises(ValueError, match="outside"):
        exp_interp(xs, ys, [1.5, 3.5])


def test_teaching_curve_values():
    curve = make_teaching_curve()
    discount_factors = [node[2] for node in curve.get_nodes()]
    expected = [0.980199, 0.958870, 0.913931, 0.868489, 0.778801]
    assert discount_factors == pytest.approx(expected, abs=1e-6)
    assert curve.get_discount_factor(0.25) == pytest.approx(0.990050, abs=1e-6)
    assert curve.get_discount_factor(0.75) == pytest.approx(0.969476, abs=1e-6)
    assert curve.get_discount_factor(1.5) == pytest.approx(0.936131, abs=1e-6)
    assert curve.get_discount_factor(2.5) == pytest.approx(0.890921, abs=1e-6)
    assert curve.get_discount_factor(4) == pytest.approx(0.822423, abs=1e-6)
    assert curve.get_zero_rate(0.75) == pytest.approx(0.041333, abs=1e-6)
    assert curve.get_zero_rate(2.5) == pytest.approx(0.0462)
    assert curve.get_zero_rate(4) == pytest.approx(0.048875)


def test_accumulation_factor_has_two_names():
    curve = make_teaching_curve()
    for maturity in (0, 0.25, 2, 2.5, 5):
        assert curve.get_AtMat(maturity) == curve.get_accumulation_factor(maturity)
    assert curve.get_accumulation_factor(2) == pytest.approx(1.094174, abs=1e-6)
    assert curve.get_accumulation_factor(5) == pytest.approx(1.284025, abs=1e-6)


def test_forward_rates_on_the_teaching_curve():
    curve = make_teaching_curve()
    starts = [0, 0.5, 1, 2, 3]
    ends = [0.5, 1, 2, 3, 5]
    forwards = [curve.get_forward_rate(start, end) for start, end in zip(starts, ends)]
    assert forwards == pytest.approx([0.0400, 0.0440, 0.0480, 0.0510, 0.0545])
    assert curve.get_forward_rate(1, 3) == pytest.approx(0.0495)
    with pytest.raises(ValueError, match="later than start"):
        curve.get_forward_rate(2, 2)
    with pytest.raises(ValueError, match="later than start"):
        curve.get_forward_rate(3, 2)
    with pytest.raises(ValueError, match="outside the curve"):
        curve.get_forward_rate(4, 6)


def test_zero_rate_is_the_time_weighted_average_of_forwards():
    curve = make_teaching_curve()
    nodes = [0, 0.5, 1, 2, 3, 5]
    total = 0.0
    for start, end in zip(nodes[:-1], nodes[1:]):
        total += curve.get_forward_rate(start, end) * (end - start)
    assert total / 5 == pytest.approx(curve.get_zero_rate(5))
    assert total / 5 == pytest.approx(0.05)


def test_get_nodes_leaves_out_today():
    curve = make_teaching_curve()
    nodes = curve.get_nodes()
    assert len(nodes) == 5
    assert nodes[0] == (0.5, 0.040, pytest.approx(math.exp(-0.02)))
    maturities, discount_factors = curve.get_zero_curve()
    assert maturities == [0, 0.5, 1, 2, 3, 5]
    assert discount_factors[0] == 1.0


def test_repr_of_a_curve_names_its_class():
    assert repr(make_teaching_curve()) == "ZeroCurve(5 nodes, last at 5 years)"
    assert repr(ZeroCurve()) == "ZeroCurve(0 nodes)"
    assert repr(YieldCurve()) == "YieldCurve(0 nodes)"


def test_shifted_moves_every_zero_rate_and_leaves_the_original():
    curve = make_teaching_curve()
    higher = curve.shifted(0.01)
    assert type(higher) is ZeroCurve
    assert higher.maturities == curve.maturities
    assert higher.zero_rates == pytest.approx([rate + 0.01 for rate in curve.zero_rates])
    assert curve.get_zero_rate(2) == pytest.approx(0.045)
    assert curve.shifted(-0.01).get_zero_rate(2.5) == pytest.approx(0.0362)
    same = curve.shifted(0)
    assert same.discount_factors == pytest.approx(curve.discount_factors, rel=1e-14)


def test_shifted_of_a_bootstrapped_curve_is_a_plain_zero_curve():
    curve = YieldCurve()
    curve.set_constituent_portfolio(make_bootstrap_portfolio())
    curve.bootstrap()
    higher = curve.shifted(0.0001)
    assert type(higher) is ZeroCurve
    assert higher.get_zero_rate(2) == pytest.approx(curve.get_zero_rate(2) + 0.0001)


def test_zero_curve_from_csv():
    curve = zero_curve_from_csv(os.path.join(DATA_FOLDER, "zero_curve_2026-12-16.csv"))
    assert type(curve) is ZeroCurve
    assert len(curve.get_nodes()) == 11
    assert curve.maturities[-1] == 5
    assert curve.get_discount_factor(2) == pytest.approx(0.9157233, abs=1e-6)
    assert curve.get_zero_rate(5) == pytest.approx(0.04285423)


def test_zero_curve_from_csv_needs_both_columns(tmp_path):
    path = tmp_path / "no_rates.csv"
    path.write_text("maturity_years,discount_factor\n1.0,0.95\n")
    with pytest.raises(ValueError, match="zero_rate"):
        zero_curve_from_csv(path)


def test_overriding_an_add_method_does_not_break_the_base_class():
    class CountingCurve(YieldCurve):
        def add_discount_factor(self, maturity):
            raise RuntimeError("the base class must not call this")

        def add_zero_rate(self):
            raise RuntimeError("the base class must not call this")

    curve = CountingCurve()
    curve.set_constituent_portfolio(make_bootstrap_portfolio())
    curve.bootstrap()
    assert curve.maturities == [0, 0.25, 0.5, 1, 2]
    assert curve.shifted(0.01).get_zero_rate(1) == pytest.approx(curve.get_zero_rate(1) + 0.01)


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


def test_pv_minus_price_is_npv():
    curve = make_teaching_curve()
    bill = BankBill(face_value=100, maturity=0.25, ytm=0.041)
    bond = Bond(face_value=100, maturity=2, coupon=0.05, frequency=2, ytm=0.046)
    assert bill.price == pytest.approx(98.9854, abs=1e-4)
    assert curve.pv(bill) == pytest.approx(99.0050, abs=1e-4)
    assert curve.npv(bill) == pytest.approx(0.0196, abs=1e-4)
    assert bond.price == pytest.approx(100.7560, abs=1e-4)
    assert curve.pv(bond) == pytest.approx(100.8659, abs=1e-4)
    assert curve.npv(bond) == pytest.approx(0.1099, abs=1e-4)
    for instrument in (bill, bond):
        assert curve.pv(instrument) - instrument.price == pytest.approx(curve.npv(instrument))


def test_notebook_5_portfolio():
    curve = make_teaching_curve()
    portfolio = Portfolio()
    portfolio.add_instrument(BankBill(face_value=100, maturity=0.25, ytm=0.041))
    portfolio.add_instrument(Bond(face_value=100, maturity=2, coupon=0.05, frequency=2, ytm=0.046))
    portfolio.add_instrument(Bond(face_value=100, maturity=3, coupon=0.04, frequency=2, ytm=0.0475))
    portfolio.add_instrument(BankBill(face_value=100, maturity=0.5, ytm=0.0405))
    assert portfolio.total_value() == pytest.approx(395.6824, abs=1e-4)
    assert curve.pv(portfolio) == pytest.approx(395.8368, abs=1e-4)
    assert curve.npv(portfolio) == pytest.approx(0.1544, abs=1e-4)
    parts = sum(curve.npv(instrument) for instrument in portfolio.get_instruments())
    assert curve.npv(portfolio) == pytest.approx(parts)


def test_npv_of_plain_cash_flows_on_the_teaching_curve():
    cash_flows = CashFlows()
    cash_flows.add_cash_flow(1, 1000)
    cash_flows.add_cash_flow(2.5, 1500)
    curve = make_teaching_curve()
    assert curve.npv(cash_flows) == pytest.approx(2295.25, abs=0.005)
    assert curve.pv(cash_flows) == pytest.approx(curve.npv(cash_flows))


def test_npv_accepts_an_object_with_only_the_older_methods():
    class OlderCashFlows:
        def get_maturities(self):
            return [1, 2.5]

        def get_cash_flow(self, maturity):
            return {1: 1000, 2.5: 1500}[maturity]

    curve = make_teaching_curve()
    assert curve.npv(OlderCashFlows()) == pytest.approx(2295.25, abs=0.005)
    assert curve.pv(OlderCashFlows()) == pytest.approx(2295.25, abs=0.005)
    with pytest.raises(TypeError):
        curve.npv([1000, 1500])


def test_overriding_get_discount_factor_changes_npv():
    class NoDiscounting(ZeroCurve):
        def get_discount_factor(self, maturity):
            return 1.0

    curve = NoDiscounting()
    curve.add_zero_rate(5, 0.05)
    bond = Bond(face_value=100, maturity=2, coupon=0.05, frequency=2, ytm=0.046)
    assert curve.npv(bond) == pytest.approx(sum(bond.get_amounts()))
    assert curve.pv(bond) == pytest.approx(110)


def test_npv_beyond_the_last_node_raises():
    bond = Bond(face_value=100, maturity=7, coupon=0.05, frequency=2, ytm=0.05)
    with pytest.raises(ValueError, match="maturity 5.5 is outside the curve"):
        make_teaching_curve().pv(bond)


# -------------------------------------------------------- DV01 and duration

def test_dv01_and_duration_of_a_single_cash_flow():
    curve = make_teaching_curve()
    payment = CashFlows()
    payment.add_cash_flow(5, 100)
    assert curve_duration(curve, payment) == pytest.approx(5.0, abs=1e-5)
    assert dv01(curve, payment) == pytest.approx(5 * 0.0001 * curve.pv(payment), rel=1e-6)
    nothing = CashFlows()
    with pytest.raises(ValueError, match="present value is 0"):
        curve_duration(curve, nothing)


def test_dv01_and_duration_on_the_rba_curve():
    curve = zero_curve_from_csv(os.path.join(DATA_FOLDER, "zero_curve_2026-12-16.csv"))
    bill_6m = BankBill(100, maturity=0.5, ytm=0.0522)
    bond_1y = Bond(100, 1, 0.04968, 2, ytm=0.04968)
    bond_3y = Bond(100, 3, 0.04326, 2, ytm=0.04326)
    bond_5y = Bond(100, 5, 0.0434, 2, ytm=0.0434)
    instruments = [bill_6m, bond_1y, bond_3y, bond_5y]
    dv01s = [dv01(curve, instrument) for instrument in instruments]
    durations = [curve_duration(curve, instrument) for instrument in instruments]
    assert dv01s == pytest.approx([0.0049, 0.0099, 0.0285, 0.0455], abs=5e-5)
    assert durations == pytest.approx([0.50, 0.99, 2.85, 4.55], abs=5e-3)
    assert curve.pv(bond_5y) == pytest.approx(100.00, abs=5e-3)
    assert curve.shifted(0.01).pv(bond_5y) == pytest.approx(95.56, abs=5e-3)
    assert curve.shifted(0.02).pv(bond_5y) == pytest.approx(91.33, abs=5e-3)
    portfolio = Portfolio()
    for instrument in instruments:
        portfolio.add_instrument(instrument)
    assert dv01(curve, portfolio) == pytest.approx(sum(dv01s))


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
    with pytest.raises(ValueError, match="cash flow at 1 year is beyond the last curve node"):
        curve.bootstrap()


def test_bootstrap_error_message_uses_short_numbers():
    bill = BankBill(face_value=100, days=180, ytm=0.05)
    bond = Bond(face_value=100, maturity=1, coupon=0.06, frequency=2, ytm=0.06)
    portfolio = Portfolio()
    portfolio.add_instrument(bill)
    portfolio.add_instrument(bond)
    curve = YieldCurve()
    curve.set_constituent_portfolio(portfolio)
    with pytest.raises(ValueError) as error_info:
        curve.bootstrap()
    message = str(error_info.value)
    assert "maturing at 1 year:" in message
    assert "cash flow at 0.5 years is beyond the last curve node (0.493151 years)" in message


def test_bootstrap_accepts_a_zero_coupon_bond_beyond_the_last_node():
    # A zero-coupon bond pays nothing before maturity, so it needs no earlier node
    bill = BankBill(face_value=100, maturity=0.5, ytm=0.05)
    zero_coupon_bond = Bond(face_value=100, maturity=2, coupon=0, frequency=1, ytm=0.05)
    portfolio = Portfolio()
    portfolio.add_instrument(bill)
    portfolio.add_instrument(zero_coupon_bond)
    curve = YieldCurve()
    curve.set_constituent_portfolio(portfolio)
    curve.bootstrap()
    assert curve.maturities == [0, 0.5, 2]
    assert curve.get_discount_factor(2) == pytest.approx(1 / 1.05 ** 2)
    assert curve.npv(zero_coupon_bond) == pytest.approx(0, abs=1e-10)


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


def test_bootstrap_without_a_portfolio_gives_a_clear_error():
    curve = YieldCurve()
    with pytest.raises(ValueError, match="set_constituent_portfolio"):
        curve.bootstrap()


def test_bootstrap_builds_cash_flows_without_set_cash_flows():
    portfolio = Portfolio()
    portfolio.add_instrument(Bond(100, maturity=1.5, coupon=0.05, frequency=2, ytm=0.046))
    portfolio.add_instrument(Bond(100, maturity=1, coupon=0.04, frequency=2, ytm=0.044))
    portfolio.add_instrument(BankBill(100, maturity=0.5, ytm=0.042))
    portfolio.add_instrument(BankBill(100, maturity=0.25, ytm=0.040))
    curve = YieldCurve()
    curve.set_constituent_portfolio(portfolio)
    curve.bootstrap()
    discount_factors = [discount_factor for maturity, rate, discount_factor in curve.get_nodes()]
    assert discount_factors == pytest.approx([0.990099, 0.979432, 0.957392, 0.933965], abs=1e-6)
    zero_rates = [rate for maturity, rate, discount_factor in curve.get_nodes()]
    assert zero_rates == pytest.approx([0.039801, 0.041565, 0.043543, 0.045545], abs=1e-6)
    for instrument in portfolio.get_instruments():
        assert abs(curve.npv(instrument)) < 1e-9
    assert abs(curve.npv(portfolio)) < 1e-9
    assert repr(curve) == "YieldCurve(4 nodes, last at 1.5 years)"


def test_bootstrap_names_the_gap_in_notebook_6():
    portfolio = Portfolio()
    portfolio.add_instrument(BankBill(100, maturity=0.25, ytm=0.040))
    portfolio.add_instrument(BankBill(100, maturity=0.5, ytm=0.042))
    portfolio.add_instrument(Bond(100, maturity=1, coupon=0.04, frequency=2, ytm=0.044))
    portfolio.add_instrument(Bond(100, maturity=1.5, coupon=0.05, frequency=2, ytm=0.046))
    portfolio.add_instrument(Bond(100, maturity=2.5, coupon=0.05, frequency=2, ytm=0.047))
    curve = YieldCurve()
    curve.set_constituent_portfolio(portfolio)
    message = (
        "cannot bootstrap the bond maturing at 2.5 years: its cash flow at 2 years is "
        "beyond the last curve node"
    )
    with pytest.raises(ValueError, match=message):
        curve.bootstrap()


def test_bootstrap_uses_a_subclass_of_bond_as_its_author_wrote_it():
    class DiscountedBond(Bond):
        def get_price(self):
            return self.price - 1.0

    portfolio = Portfolio()
    portfolio.add_instrument(BankBill(100, maturity=0.5, ytm=0.042))
    portfolio.add_instrument(DiscountedBond(100, maturity=1, coupon=0.04, frequency=2, ytm=0.044))
    curve = YieldCurve()
    curve.set_constituent_portfolio(portfolio)
    curve.bootstrap()
    plain = Bond(100, maturity=1, coupon=0.04, frequency=2, ytm=0.044)
    expected = (plain.price - 1.0 - 2.0 * curve.get_discount_factor(0.5)) / 102.0
    assert curve.get_discount_factor(1) == pytest.approx(expected)


def test_np_is_still_a_name_in_the_curve_module():
    # Older code that star-imports the module may use np from it
    import curve_classes_and_functions

    assert curve_classes_and_functions.np.isclose(1.0, 1.0)
