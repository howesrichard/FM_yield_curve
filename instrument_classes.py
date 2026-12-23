"""Cash flows, bank bills, bonds and portfolios.

Conventions used by every class in this module:

- Time is measured in years from today, so a maturity of 0.25 is three months.
- Cash flows are seen from the buyer's side: the price paid today is a negative
  amount at time 0, and coupons and face value received later are positive.
- A bank bill yield is a simple interest rate.
- A bond yield is compounded at the bond's coupon frequency.
"""


class CashFlows:
    """A list of cash flows, each one an amount paid at a maturity (in years)."""

    def __init__(self):
        self.maturities = []
        self.amounts = []

    def add_cash_flow(self, maturity, amount):
        """Add one cash flow to the list."""
        self.maturities.append(maturity)
        self.amounts.append(amount)

    def get_cash_flow(self, maturity):
        """Return the amount at a maturity, or None if there is no cash flow then.

        If several cash flows share the maturity (as in a Portfolio), only the
        first one is returned. Use get_cash_flows() to see all of them.
        """
        if maturity in self.maturities:
            return self.amounts[self.maturities.index(maturity)]
        else:
            return None

    def get_maturities(self):
        """Return a list of the maturities."""
        return list(self.maturities)

    def get_amounts(self):
        """Return a list of the amounts."""
        return list(self.amounts)

    def get_cash_flows(self):
        """Return all cash flows as a list of (maturity, amount) pairs."""
        return list(zip(self.maturities, self.amounts))

    def clear_cash_flows(self):
        """Remove every cash flow from the list."""
        self.maturities = []
        self.amounts = []


class Bank_bill(CashFlows):
    """A bank bill: pay the price today, receive the face value at maturity.

    The yield is a simple interest rate: price = face_value / (1 + ytm * maturity).

    Give the constructor a yield or a price and it works out the other one:

    - ytm only: the price is calculated from the yield.
    - price only: the yield is calculated from the price.
    - neither: the yield is 0, so the price equals the face value.
    - both: they are stored exactly as given and are not checked against each
      other, so it is up to you that they agree.

    Changing the face value or the maturity reprices the bill at its current
    yield. The cash flow list is only built when you call set_cash_flows(), so
    call it again after changing the bill.
    """

    def __init__(self, face_value=100, maturity=0.25, ytm=None, price=None):
        super().__init__()
        self.face_value = face_value
        self.maturity = maturity
        if ytm is not None and price is not None:
            self.ytm = ytm
            self.price = price
        elif price is not None:
            self.price = price
            self.ytm = (face_value / price - 1) / maturity
        else:
            self.ytm = 0.0 if ytm is None else ytm
            self.price = face_value / (1 + self.ytm * maturity)

    def set_face_value(self, face_value):
        """Set the face value and reprice at the current yield."""
        self.face_value = face_value
        self.price = self.face_value / (1 + self.ytm * self.maturity)

    def set_maturity(self, maturity):
        """Set the maturity (in years) and reprice at the current yield."""
        self.maturity = maturity
        self.price = self.face_value / (1 + self.ytm * self.maturity)

    def set_ytm(self, ytm):
        """Set the yield (simple interest) and calculate the price."""
        self.ytm = ytm
        self.price = self.face_value / (1 + ytm * self.maturity)

    def set_price(self, price):
        """Set the price and calculate the yield (simple interest)."""
        self.price = price
        self.ytm = (self.face_value / price - 1) / self.maturity

    def get_price(self):
        return self.price

    def get_face_value(self):
        return self.face_value

    def get_maturity(self):
        return self.maturity

    def get_ytm(self):
        return self.ytm

    def set_cash_flows(self):
        """Build the cash flow list: the price out today, the face value back at maturity.

        Any cash flows already in the list are replaced, so calling this twice
        does not double them up.
        """
        self.clear_cash_flows()
        self.add_cash_flow(0, -self.price)
        self.add_cash_flow(self.maturity, self.face_value)


class Bond(CashFlows):
    """A coupon bond valued on a coupon date.

    coupon is the annual coupon rate as a decimal and frequency is the number
    of coupons per year. The yield is compounded at the coupon frequency.
    maturity * frequency must be a whole number of coupon periods, so a
    maturity of 1.5 years is fine for a semi-annual bond.

    Give the constructor a yield and the price is calculated from it. With no
    yield and no price the yield is 0. If you give a price as well as a yield,
    both are stored exactly as given and are not checked against each other.
    If you give only a price, the yield is left as None, because this class
    has no method that solves for a bond's yield from its price.

    Changing the face value, maturity, coupon or frequency reprices the bond at
    its current yield. The cash flow list is only built when you call
    set_cash_flows(), so call it again after changing the bond.
    """

    def __init__(self, face_value=100, maturity=3, coupon=0, frequency=4, ytm=None, price=None):
        super().__init__()
        self.face_value = face_value
        self.maturity = maturity
        self.coupon = coupon
        self.frequency = frequency
        if price is not None:
            self.ytm = ytm
            self.price = price
        else:
            self.ytm = 0.0 if ytm is None else ytm
            self.price = self._price_from_ytm(self.ytm)

    def _number_of_periods(self):
        """Return the number of coupon periods to maturity, which must be whole."""
        periods = self.maturity * self.frequency
        whole_periods = round(periods)
        if whole_periods < 1 or abs(periods - whole_periods) > 1e-9:
            raise ValueError(
                f"maturity * frequency must be a whole number of coupon periods, "
                f"but {self.maturity} * {self.frequency} = {periods}"
            )
        return whole_periods

    def _price_from_ytm(self, ytm):
        """Return the price at a yield compounded at the coupon frequency."""
        coupon_payment = self.face_value * self.coupon / self.frequency
        n_periods = self._number_of_periods()
        rate_per_period = ytm / self.frequency
        if rate_per_period == 0:
            # Nothing is discounted at a zero yield: the price is the plain sum
            return coupon_payment * n_periods + self.face_value
        discount = (1 + rate_per_period) ** (-n_periods)
        return coupon_payment * (1 - discount) / rate_per_period + self.face_value * discount

    def _reprice(self):
        """Reprice at the current yield after an attribute has changed.

        Nothing happens if the yield is unknown, or while maturity * frequency
        is not a whole number (for example part way through changing both).
        """
        periods = self.maturity * self.frequency
        if self.ytm is not None and round(periods) >= 1 and abs(periods - round(periods)) <= 1e-9:
            # Not self.set_ytm(): a subclass may override set_ytm with another signature
            self.price = self._price_from_ytm(self.ytm)

    def set_face_value(self, face_value):
        """Set the face value and reprice at the current yield."""
        self.face_value = face_value
        self._reprice()

    def set_maturity(self, maturity):
        """Set the maturity (in years) and reprice at the current yield."""
        self.maturity = maturity
        self._reprice()

    def set_coupon(self, coupon):
        """Set the annual coupon rate (a decimal) and reprice at the current yield."""
        self.coupon = coupon
        self._reprice()

    def set_frequency(self, frequency):
        """Set the number of coupons per year and reprice at the current yield."""
        self.frequency = frequency
        self._reprice()

    def set_ytm(self, ytm):
        """Set the yield (compounded at the coupon frequency) and calculate the price."""
        self.ytm = ytm
        self.price = self._price_from_ytm(ytm)

    def get_price(self):
        return self.price

    def get_face_value(self):
        return self.face_value

    def get_maturity(self):
        return self.maturity

    def get_coupon_rate(self):
        return self.coupon

    def get_frequency(self):
        return self.frequency

    def get_ytm(self):
        return self.ytm

    def set_cash_flows(self):
        """Build the cash flow list: the price out today, then coupons, then face value.

        Any cash flows already in the list are replaced, so calling this twice
        does not double them up.
        """
        n_periods = self._number_of_periods()
        coupon_payment = self.face_value * self.coupon / self.frequency
        self.clear_cash_flows()
        self.add_cash_flow(0, -self.price)
        for i in range(1, n_periods):
            self.add_cash_flow(i / self.frequency, coupon_payment)
        self.add_cash_flow(self.maturity, self.face_value + coupon_payment)


class Portfolio(CashFlows):
    """A collection of bonds and bank bills.

    set_cash_flows() copies every cash flow of every instrument into the
    portfolio's own list. Cash flows on the same date are not netted, so a
    maturity can appear more than once (time 0 appears once per instrument).
    """

    def __init__(self):
        super().__init__()
        self.bonds = []
        self.bank_bills = []

    def add_bond(self, bond):
        self.bonds.append(bond)

    def add_bank_bill(self, bank_bill):
        self.bank_bills.append(bank_bill)

    def get_bonds(self):
        return self.bonds

    def get_bank_bills(self):
        return self.bank_bills

    def set_cash_flows(self):
        """Build the cash flow list from the cash flows of every instrument.

        Any cash flows already in the list are replaced, so calling this again
        after adding an instrument does not double them up.
        """
        self.clear_cash_flows()
        for bond in self.bonds:
            for maturity, amount in bond.get_cash_flows():
                self.add_cash_flow(maturity, amount)
        for bank_bill in self.bank_bills:
            for maturity, amount in bank_bill.get_cash_flows():
                self.add_cash_flow(maturity, amount)
