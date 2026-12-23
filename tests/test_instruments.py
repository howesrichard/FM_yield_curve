"""Tests for instrument_classes.py. Run with: python3 -m pytest"""

import pytest

from instrument_classes import Bank_bill, Bond, CashFlows, Portfolio


def test_bill_is_priced_in_the_constructor():
    bill = Bank_bill(face_value=100, maturity=0.25, ytm=0.02)
    assert bill.get_price() == pytest.approx(100 / 1.005)


def test_bill_yield_and_price_are_inverses():
    bill = Bank_bill(face_value=100, maturity=0.25)
    bill.set_price(99)
    assert bill.get_ytm() == pytest.approx(0.040404, abs=1e-6)
    bill.set_ytm(bill.get_ytm())
    assert bill.get_price() == pytest.approx(99)


def test_bill_from_price_only_gets_a_yield():
    bill = Bank_bill(face_value=100, maturity=0.5, price=97.0874)
    assert bill.get_ytm() == pytest.approx(0.06, abs=1e-5)


def test_bill_reprices_when_maturity_changes():
    bill = Bank_bill(face_value=100, maturity=0.25, ytm=0.05)
    bill.set_maturity(0.5)
    assert bill.get_price() == pytest.approx(100 / 1.025)


def test_bond_is_priced_in_the_constructor():
    bond = Bond(face_value=100, maturity=2, coupon=0.05, frequency=4, ytm=0.04)
    assert bond.get_price() == pytest.approx(101.9129, abs=1e-4)


def test_bond_formula_equals_sum_of_discounted_cash_flows():
    bond = Bond(face_value=100, maturity=3, coupon=0.06, frequency=2, ytm=0.045)
    bond.set_cash_flows()
    total = 0.0
    for maturity, amount in bond.get_cash_flows()[1:]:
        total += amount / (1 + 0.045 / 2) ** (maturity * 2)
    assert bond.get_price() == pytest.approx(total)


def test_par_bond_prices_at_face_value():
    bond = Bond(face_value=100, maturity=1, coupon=0.05, frequency=2, ytm=0.05)
    assert bond.get_price() == pytest.approx(100)


def test_bond_at_zero_yield_is_the_plain_sum_of_its_cash_flows():
    bond = Bond(face_value=100, maturity=2, coupon=0.05, frequency=2)
    bond.set_ytm(0)
    assert bond.get_price() == pytest.approx(110)


def test_default_bond_can_be_created_and_priced():
    assert Bond().get_price() == pytest.approx(100)


@pytest.mark.parametrize("maturity", [1.0, 1.5, 2.0])
def test_bond_accepts_float_maturities(maturity):
    bond = Bond(face_value=100, maturity=maturity, coupon=0.05, frequency=2, ytm=0.05)
    bond.set_cash_flows()
    assert len(bond.get_cash_flows()) == 1 + round(maturity * 2)
    assert bond.get_maturities()[-1] == maturity
    assert bond.get_price() == pytest.approx(100)


def test_bond_rejects_a_part_coupon_period():
    with pytest.raises(ValueError, match="whole number"):
        Bond(face_value=100, maturity=1.25, coupon=0.05, frequency=2, ytm=0.05)


def test_bond_reprices_when_built_with_setters():
    bond = Bond()
    bond.set_maturity(1)
    bond.set_coupon(0.04)
    bond.set_frequency(2)
    bond.set_ytm(0.03)
    assert bond.get_price() == pytest.approx(100.9779, abs=1e-4)
    bond.set_coupon(0.03)
    assert bond.get_price() == pytest.approx(100)
    assert bond.get_frequency() == 2


def test_set_cash_flows_twice_does_not_duplicate():
    bond = Bond(face_value=100, maturity=1, coupon=0.05, frequency=2, ytm=0.05)
    bond.set_cash_flows()
    bond.set_ytm(0.06)
    bond.set_cash_flows()
    assert len(bond.get_cash_flows()) == 3
    assert bond.get_cash_flow(0) == pytest.approx(-bond.get_price())

    bill = Bank_bill(ytm=0.05)
    bill.set_cash_flows()
    bill.set_cash_flows()
    assert len(bill.get_cash_flows()) == 2


def test_portfolio_keeps_every_cash_flow():
    bill = Bank_bill(face_value=100, maturity=0.5, ytm=0.03)
    bill.set_cash_flows()
    bond = Bond(face_value=100, maturity=1, coupon=0.04, frequency=2, ytm=0.03)
    bond.set_cash_flows()
    portfolio = Portfolio()
    portfolio.add_bank_bill(bill)
    portfolio.add_bond(bond)
    portfolio.set_cash_flows()
    portfolio.set_cash_flows()
    assert len(portfolio.get_cash_flows()) == 5
    total = sum(bill.get_amounts()) + sum(bond.get_amounts())
    assert sum(portfolio.get_amounts()) == pytest.approx(total)


def test_cash_flows_basic_lookups():
    cash_flows = CashFlows()
    cash_flows.add_cash_flow(1, 1000)
    cash_flows.add_cash_flow(2.5, 1500)
    assert cash_flows.get_cash_flows() == [(1, 1000), (2.5, 1500)]
    assert cash_flows.get_cash_flow(2.5) == 1500
    assert cash_flows.get_cash_flow(3) is None
