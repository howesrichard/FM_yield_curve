"""Tests for instrument_classes.py. Run with: python3 -m pytest

The older tests use the class name Bank_bill (the original name) and the
get_price()-style methods, as code written for earlier versions does. The
newer tests use the preferred name BankBill and read attributes.
"""

import pytest

from instrument_classes import Bank_bill, BankBill, Bond, CashFlows, Portfolio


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


# ------------------------------------------------------------------- names

def test_old_and_new_class_names_are_the_same_class():
    assert BankBill is Bank_bill
    assert Bank_bill.__name__ == "Bank_bill"
    assert repr(BankBill()).startswith("BankBill(")


def test_repr_of_each_class():
    bill = BankBill(face_value=100, days=90, ytm=0.0494)
    assert repr(bill) == "BankBill(face_value=100, maturity=0.2466, ytm=4.9400%, price=98.7966)"
    bond = Bond(face_value=100, maturity=3, coupon=0.045, frequency=2, ytm=0.045)
    expected = "Bond(face_value=100, maturity=3, coupon=4.5000%, frequency=2, ytm=4.5000%, "
    assert repr(bond) == expected + "price=100.0000)"
    cash_flows = CashFlows()
    cash_flows.add_cash_flow(0, -100)
    cash_flows.add_cash_flow(0.5, 2.25)
    cash_flows.add_cash_flow(1, 102.25)
    assert repr(cash_flows) == "CashFlows(3 cash flows)"

    class ForwardBill(BankBill):
        pass

    assert repr(ForwardBill()).startswith("ForwardBill(")
    unknown = Bond(face_value=100, maturity=1, coupon=0.05, frequency=1, price=100_000)
    assert "ytm=None" in repr(unknown)


# ------------------------------------------------------------- cash flows

def test_cash_flows_rejects_a_negative_maturity():
    cash_flows = CashFlows()
    with pytest.raises(ValueError, match="negative"):
        cash_flows.add_cash_flow(-1, 100)
    assert cash_flows.get_cash_flows() == []


def test_plain_cash_flows_have_a_set_cash_flows_that_does_nothing():
    cash_flows = CashFlows()
    cash_flows.add_cash_flow(1, 100)
    assert cash_flows.set_cash_flows() is None
    assert cash_flows.get_cash_flows() == [(1, 100)]
    cash_flows.clear_cash_flows()
    assert cash_flows.get_cash_flows() == []


def test_cash_flows_are_built_without_calling_set_cash_flows():
    bill = BankBill(face_value=100, days=90, ytm=0.0494)
    assert len(bill.get_cash_flows()) == 2
    assert bill.get_cash_flows()[0] == (0, pytest.approx(-98.7966, abs=1e-4))
    assert bill.get_cash_flows()[1] == (90 / 365, 100)
    bond = Bond(face_value=100, maturity=3, coupon=0.045, frequency=2, ytm=0.045)
    assert len(bond.get_cash_flows()) == 6 + 1
    assert bond.get_maturities() == [0, 0.5, 1.0, 1.5, 2.0, 2.5, 3]
    assert bond.get_amounts()[1:] == pytest.approx([2.25, 2.25, 2.25, 2.25, 2.25, 102.25])


def test_cash_flows_follow_a_change_of_yield():
    bill = BankBill(face_value=100, days=90, ytm=0.0494)
    bill.set_ytm(0.045)
    assert bill.price == pytest.approx(98.9026, abs=1e-4)
    assert bill.get_cash_flow(0) == -bill.price
    bill.set_price(98.80)
    assert bill.get_cash_flow(0) == -98.80
    bond = Bond(face_value=100, maturity=3, coupon=0.045, frequency=2, ytm=0.045)
    bond.set_ytm(0.05)
    assert bond.get_cash_flow(0) == -bond.price
    assert len(bond.get_cash_flows()) == 7


# ------------------------------------------------------------- bank bills

def test_bill_priced_by_days_matches_the_asx_example():
    bill = BankBill(face_value=1_000_000, days=90, ytm=0.05)
    assert round(bill.price, 2) == 987821.38
    assert bill.days == 90
    assert bill.maturity == 90 / 365
    by_years = BankBill(face_value=1_000_000, maturity=0.25, ytm=0.05)
    assert round(by_years.price, 2) == 987654.32


def test_bill_yield_from_price_by_days():
    bill = BankBill(face_value=100, days=90, ytm=0.0494)
    bill.set_price(98.80)
    assert bill.ytm == pytest.approx(0.04925776, abs=1e-8)
    assert BankBill(face_value=100, days=180, ytm=0.0522).price == pytest.approx(97.4904, abs=1e-4)


def test_bill_set_days_and_set_maturity():
    bill = BankBill(face_value=100, maturity=0.25, ytm=0.05)
    assert bill.days is None
    bill.set_days(180)
    assert bill.days == 180
    assert bill.maturity == 180 / 365
    assert bill.price == pytest.approx(100 / (1 + 0.05 * 180 / 365))
    bill.set_maturity(0.5)
    assert bill.days is None
    assert bill.price == pytest.approx(100 / 1.025)


def test_bill_rejects_bad_input():
    with pytest.raises(ValueError, match="face_value"):
        BankBill(face_value=0)
    with pytest.raises(ValueError, match="maturity"):
        BankBill(maturity=0)
    with pytest.raises(ValueError, match="maturity"):
        BankBill(days=-30)
    with pytest.raises(ValueError, match="price"):
        BankBill().set_price(0)
    with pytest.raises(ValueError, match="price"):
        BankBill(price=-1)


def test_unquoted_bill_is_at_par():
    bill = Bank_bill()
    assert bill.get_price() == 100
    assert bill.get_ytm() == 0
    bill.set_face_value(1000)
    bill.set_maturity(0.5)
    assert bill.get_price() == 1000
    assert bill.get_cash_flows() == [(0, -1000), (0.5, 1000)]


# ------------------------------------------------------------------ bonds

def test_bond_prices_in_notebook_4():
    def price_at(ytm):
        return Bond(face_value=100, maturity=3, coupon=0.045, frequency=2, ytm=ytm).price

    assert price_at(0.05) == pytest.approx(98.6230, abs=1e-4)
    assert price_at(0.045) == pytest.approx(100.0)
    assert price_at(0.04) == pytest.approx(101.4004, abs=1e-4)
    assert price_at(0.0) == pytest.approx(113.50)
    assert price_at(-0.01) > 113.50
    bond = Bond(face_value=100, maturity=3, coupon=0.045, frequency=2, ytm=0.05)
    assert bond.coupon_payment() == pytest.approx(2.25)
    # The annuity formula per period gives the same price as the sum of flows
    rate = 0.05 / 2
    formula = 2.25 * (1 - (1 + rate) ** -6) / rate + 100 * (1 + rate) ** -6
    assert bond.price == pytest.approx(formula)


def test_bond_yield_from_price_round_trip():
    bond = Bond(100, 3, 0.045, 2, price=98.50)
    assert bond.ytm == pytest.approx(0.0504506, abs=1e-7)
    assert bond.price == 98.50
    assert Bond(100, 3, 0.045, 2, ytm=bond.ytm).price == pytest.approx(98.50, abs=1e-8)
    assert Bond(100, 3, 0.045, 2, price=101.25).ytm == pytest.approx(0.040533, abs=1e-6)
    assert Bond(100, 10, 0.03, 2, price=87.00).ytm == pytest.approx(0.046396, abs=1e-6)


def test_bond_set_price_solves_for_the_yield():
    bond = Bond(100, 3, 0.045, 2, ytm=0.045)
    bond.set_price(98.50)
    assert bond.ytm == pytest.approx(0.0504506, abs=1e-7)
    assert bond.price == 98.50
    assert bond.get_cash_flow(0) == -98.50
    with pytest.raises(ValueError, match="price must be positive"):
        bond.set_price(0)
    with pytest.raises(ValueError, match="no yield between"):
        bond.set_price(100_000)
    assert bond.price == 98.50
    assert bond.ytm == pytest.approx(0.0504506, abs=1e-7)


def test_bond_rejects_a_dollar_coupon():
    with pytest.raises(ValueError, match="not a dollar amount"):
        Bond(coupon=50)
    with pytest.raises(ValueError, match="not a dollar amount"):
        Bond(coupon=1)
    with pytest.raises(ValueError):
        Bond(coupon=-0.01)
    bond = Bond(100, 3, 0.045, 2, ytm=0.045)
    with pytest.raises(ValueError, match="not a dollar amount"):
        bond.set_coupon(4.5)
    assert bond.coupon == 0.045


def test_bond_rejects_other_bad_input():
    with pytest.raises(ValueError, match="face_value"):
        Bond(face_value=-100)
    with pytest.raises(ValueError, match="frequency"):
        Bond(frequency=0)
    with pytest.raises(ValueError, match="frequency"):
        Bond(maturity=2, frequency=2.5)


def test_bond_matches_week_1_bond_valuation():
    bond = Bond(1000, 10, 0.05, 1, ytm=0.06)
    assert bond.price == pytest.approx(926.3991, abs=1e-4)


def test_unquoted_bond_is_at_par():
    bond = Bond(coupon=0.05, maturity=2, frequency=2)
    assert bond.price == 100
    assert bond.ytm == 0.05
    assert bond.get_cash_flow(0) == -100
    bond.set_face_value(1000)
    assert bond.price == 1000
    bond.set_coupon(0.06)
    assert bond.ytm == 0.06
    assert bond.price == 1000


def test_price_only_bond_has_a_yield():
    bond = Bond(price=95)
    assert type(bond.get_ytm()) is float
    assert Bond(ytm=bond.get_ytm()).price == pytest.approx(95)
    # A price no yield in the bracket can give is kept, with no yield
    impossible = Bond(face_value=100, maturity=1, coupon=0.05, frequency=1, price=100_000)
    assert impossible.price == 100_000
    assert impossible.ytm is None


def test_yield_and_price_both_given_are_kept():
    bill = Bank_bill(100, 0.25, 0.02, 100)
    bond = Bond(100, 3, 0.05, 2, 0.05, 100)
    assert (bill.ytm, bill.price) == (0.02, 100)
    assert (bond.ytm, bond.price) == (0.05, 100)
    bill.set_maturity(0.5)
    bond.set_maturity(2)
    assert (bill.ytm, bill.price) == (0.02, 100)
    assert (bond.ytm, bond.price) == (0.05, 100)
    assert bill.get_cash_flows() == [(0, -100), (0.5, 100)]
    assert bond.get_cash_flow(0) == -100


# ------------------------------------------------------------ quote memory

def test_price_quoted_bill_keeps_its_price():
    bill = Bank_bill()
    bill.set_price(98.75)
    bill.set_maturity(0.5)
    assert bill.price == 98.75
    assert bill.ytm == pytest.approx((100 / 98.75 - 1) / 0.5)
    bill.set_face_value(200)
    assert bill.price == 98.75
    assert bill.ytm == pytest.approx((200 / 98.75 - 1) / 0.5)


def test_yield_quoted_bond_keeps_its_yield():
    bond = Bond(100, 3, 0.045, 2, ytm=0.05)
    bond.set_maturity(5)
    assert bond.ytm == 0.05
    assert bond.price == pytest.approx(Bond(100, 5, 0.045, 2, ytm=0.05).price)
    assert len(bond.get_cash_flows()) == 11


def test_price_quoted_bond_keeps_its_price():
    bond = Bond(100, 3, 0.045, 2, price=98.50)
    bond.set_maturity(5)
    assert bond.price == 98.50
    assert Bond(100, 5, 0.045, 2, ytm=bond.ytm).price == pytest.approx(98.50, abs=1e-8)
    bond.set_ytm(0.045)
    bond.set_maturity(2)
    assert bond.ytm == 0.045
    assert bond.price == pytest.approx(100)


def test_price_assigned_directly_is_left_alone():
    bond = Bond()
    bond.price = 95
    bond.set_maturity(2)
    bond.set_coupon(0.06)
    bond.set_frequency(2)
    bond.set_cash_flows()
    assert bond.get_cash_flows()[0] == (0, -95)
    assert bond.price == 95
    assert len(bond.get_cash_flows()) == 5


def test_bond_with_part_periods_after_a_setter_has_no_stale_price():
    bond = Bond(100, 2, 0.05, 2, ytm=0.04)
    bond.set_frequency(4)
    bond.set_maturity(0.75)
    bond.set_frequency(1)
    assert bond.price is None
    assert bond.ytm == 0.04
    assert bond.get_cash_flows() == []
    with pytest.raises(ValueError, match="whole number"):
        bond.set_cash_flows()
    bond.set_maturity(1)
    assert bond.price == pytest.approx(Bond(100, 1, 0.05, 1, ytm=0.04).price)
    assert len(bond.get_cash_flows()) == 2

    quoted_by_price = Bond(100, 2, 0.05, 2, price=99)
    quoted_by_price.set_maturity(1.25)
    assert quoted_by_price.price == 99
    assert quoted_by_price.ytm is None
    quoted_by_price.set_maturity(1.5)
    assert Bond(100, 1.5, 0.05, 2, ytm=quoted_by_price.ytm).price == pytest.approx(99, abs=1e-8)


# -------------------------------------------------------------- subclasses

def test_subclass_with_a_no_argument_set_ytm_can_use_the_setters():
    class CorporateBond(Bond):
        """The shape of the corporate bond lab: set_ytm takes no argument."""

        def __init__(self):
            super().__init__()
            self.credit_spread = 0.0
            self.reference_bond = None

        def set_credit_spread(self, spread):
            self.credit_spread = spread

        def set_reference_bond(self, bond):
            self.reference_bond = bond

        def set_ytm(self):
            super().set_ytm(self.reference_bond.ytm + self.credit_spread)

    government_bond = Bond()
    government_bond.set_face_value(100)
    government_bond.set_maturity(2)
    government_bond.set_coupon(0.03)
    government_bond.set_frequency(2)
    government_bond.set_ytm(0.03)
    government_bond.set_cash_flows()
    assert government_bond.price == pytest.approx(100)

    corporate_bond = CorporateBond()
    corporate_bond.set_face_value(100)
    corporate_bond.set_maturity(2)
    corporate_bond.set_coupon(0.03)
    corporate_bond.set_frequency(2)
    corporate_bond.set_reference_bond(government_bond)
    corporate_bond.set_credit_spread(0.015)
    corporate_bond.set_ytm()
    corporate_bond.set_cash_flows()
    assert corporate_bond.ytm == pytest.approx(0.045)
    assert corporate_bond.price == pytest.approx(Bond(100, 2, 0.03, 2, ytm=0.045).price)
    assert corporate_bond.get_cash_flow(0) == -corporate_bond.price
    assert repr(corporate_bond).startswith("CorporateBond(")


def test_subclass_that_prices_itself_is_left_alone():
    class HandPricedBond(Bond):
        def set_ytm(self):
            self.ytm = 0.06
            self.price = 97.0

    bond = HandPricedBond()
    bond.set_ytm()
    bond.set_maturity(2)
    bond.set_coupon(0.05)
    bond.set_frequency(2)
    bond.set_cash_flows()
    assert (bond.ytm, bond.price) == (0.06, 97.0)
    assert bond.get_cash_flows()[0] == (0, -97.0)


def test_subclass_spread_is_applied_once():
    class SpreadBond(Bond):
        def set_ytm(self, ytm):
            super().set_ytm(ytm + 0.01)

    bond = SpreadBond(100, 2, 0.05, 2)
    bond.set_ytm(0.05)
    assert bond.ytm == pytest.approx(0.06)
    price_before = bond.price
    assert price_before == pytest.approx(Bond(100, 2, 0.05, 2, ytm=0.06).price)
    bond.set_face_value(100)
    assert bond.ytm == pytest.approx(0.06)
    assert bond.price == pytest.approx(price_before)
    bond.set_coupon(0.06)
    bond.set_maturity(2)
    bond.set_frequency(2)
    assert bond.ytm == pytest.approx(0.06)
    assert bond.price == pytest.approx(100)


def test_subclass_set_cash_flows_is_not_called_by_the_base_class():
    class AmortisingNote(Bond):
        def __init__(self, face_value, maturity, ytm, repayment):
            super().__init__(face_value, maturity, 0.0, 1, ytm=ytm)
            self.repayment = repayment

        def set_cash_flows(self):
            # Needs self.repayment, which exists only after super().__init__()
            self.clear_cash_flows()
            self.add_cash_flow(0, -self.price)
            self.add_cash_flow(self.maturity, self.face_value - self.repayment)

    note = AmortisingNote(100, 2, 0.05, repayment=10)
    note.set_maturity(3)
    note.set_ytm(0.04)
    note.set_face_value(200)
    assert note.price == pytest.approx(200 / 1.04 ** 3)
    note.set_cash_flows()
    assert note.get_cash_flows()[1] == (3, 190)

    class LoudBill(BankBill):
        def set_cash_flows(self):
            raise RuntimeError("the base class must not call this")

        def set_ytm(self):
            raise RuntimeError("the base class must not call this")

        def add_cash_flow(self, maturity):
            raise RuntimeError("the base class must not call this")

        def clear_cash_flows(self, everything):
            raise RuntimeError("the base class must not call this")

    bill = LoudBill(face_value=100, days=90, ytm=0.05)
    bill.set_maturity(0.5)
    bill.set_face_value(1000)
    bill.set_days(90)
    bill.set_price(990)
    assert bill.get_cash_flows() == [(0, -990), (90 / 365, 1000)]


def test_overridden_adders_are_not_called_by_the_portfolio():
    class LoudPortfolio(Portfolio):
        def add_bond(self, bond, note):
            raise RuntimeError("the base class must not call this")

        def add_bank_bill(self, bank_bill, note):
            raise RuntimeError("the base class must not call this")

        def set_cash_flows(self, note):
            raise RuntimeError("the base class must not call this")

    portfolio = LoudPortfolio()
    portfolio.add_instrument(BankBill(ytm=0.05))
    portfolio.add_instrument(Bond(100, 1, 0.05, 2, ytm=0.05))
    assert len(portfolio.get_cash_flows()) == 5


def test_portfolio_adders_do_not_call_an_overridden_set_cash_flows():
    class LoudPortfolio(Portfolio):
        def set_cash_flows(self, note):
            raise RuntimeError("the base class must not call this")

    portfolio = LoudPortfolio()
    portfolio.add_bank_bill(BankBill(ytm=0.05))
    portfolio.add_bond(Bond(100, 1, 0.05, 2, ytm=0.05))
    portfolio.add_instrument(Bond(100, 2, 0.05, 2, ytm=0.05))
    assert len(portfolio.get_cash_flows()) == 10


def test_bond_set_frequency_rejects_what_the_constructor_rejects():
    bond = Bond(face_value=100, maturity=3, coupon=0.05, frequency=2, ytm=0.05)
    for bad_frequency in (0, -2, 2.5):
        with pytest.raises(ValueError, match="frequency must be a positive whole number"):
            bond.set_frequency(bad_frequency)
    # A rejected value leaves the bond as it was
    assert bond.frequency == 2
    assert bond.price == pytest.approx(100)
    bond.set_frequency(1)
    assert bond.price == pytest.approx(100)


# -------------------------------------------------------------- portfolios

def make_notebook_4_portfolio():
    portfolio = Portfolio()
    portfolio.add_instrument(BankBill(face_value=100, days=90, ytm=0.0494))
    portfolio.add_instrument(BankBill(face_value=100, days=180, ytm=0.0522))
    portfolio.add_instrument(Bond(100, maturity=2, coupon=0.045, frequency=2, ytm=0.04465))
    portfolio.add_instrument(Bond(100, maturity=3, coupon=0.045, frequency=2, ytm=0.04326))
    return portfolio


def test_portfolio_add_instrument_and_total_value():
    portfolio = make_notebook_4_portfolio()
    assert len(portfolio.get_bank_bills()) == 2
    assert len(portfolio.get_bonds()) == 2
    assert repr(portfolio) == "Portfolio(2 bank bills, 2 bonds)"
    prices = [instrument.price for instrument in portfolio.get_instruments()]
    assert prices == pytest.approx([98.7966, 97.4904, 100.0663, 100.4847], abs=1e-4)
    assert portfolio.total_value() == pytest.approx(sum(prices))
    assert portfolio.total_value() == pytest.approx(396.84, abs=0.005)
    with pytest.raises(TypeError, match="str"):
        portfolio.add_instrument("a bond")
    with pytest.raises(TypeError):
        portfolio.add_instrument(CashFlows())


def test_portfolio_cash_flows_are_current_and_not_netted():
    portfolio = make_notebook_4_portfolio()
    assert len(portfolio.get_cash_flows()) == 16
    assert portfolio.get_maturities().count(0) == 4
    paid_today = sum(amount for maturity, amount in portfolio.get_cash_flows() if maturity == 0)
    assert paid_today == pytest.approx(-396.84, abs=0.005)
    assert len(set(portfolio.get_maturities())) == 9
    assert isinstance(portfolio.get_instruments()[0], BankBill)
    assert isinstance(portfolio.get_instruments()[-1], Bond)


def test_portfolio_add_methods_return_nothing_and_rebuild():
    portfolio = Portfolio()
    assert portfolio.add_bank_bill(BankBill(ytm=0.05)) is None
    assert len(portfolio.get_cash_flows()) == 2
    bond = Bond(100, 1, 0.05, 2, ytm=0.05)
    assert portfolio.add_bond(bond) is None
    assert len(portfolio.get_cash_flows()) == 5
    bond.set_ytm(0.06)
    portfolio.set_cash_flows()
    assert portfolio.get_cash_flows()[0] == (0, -bond.price)
