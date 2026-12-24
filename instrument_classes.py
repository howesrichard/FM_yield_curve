"""Cash flows, bank bills, bonds and portfolios.

The classes in this module are built step by step in notebooks 3 and 4 of
FM_yield_curve. Import them from a notebook in the same folder with:

    from instrument_classes import CashFlows, BankBill, Bond, Portfolio

Conventions used by every class in this module:

- Time is measured in years from today, so a maturity of 0.25 is three months.
  A bank bill can also be given a number of days, which is converted to years
  with days / 365.
- Rates and yields are decimals per year: 0.05 is 5%.
- Cash flows are seen from the buyer's side: the price paid today is a negative
  amount at time 0, and coupons and face value received later are positive.
- A bank bill yield is a simple interest rate.
- A bond yield is compounded at the bond's coupon frequency, and a bond is
  valued on a coupon date (a whole number of coupon periods to maturity).

What an instrument keeps fixed: a bill or bond remembers whether you quoted a
yield or a price for it, and keeps that fixed when you change anything else.

Two older habits are kept so that code written for earlier versions still
runs. The class Bank_bill has a second, preferred name, BankBill. And the
instruments have get_price()-style methods that only return an attribute: in
new code read the attribute (bill.price) instead.
"""

from scipy.optimize import brentq


def _format_percent(value):
    """Return a rate as text with four decimals (4.5000%), or "None" if unknown."""
    if value is None:
        return "None"
    return f"{value:.4%}"


def _format_number(value):
    """Return a number as text with four decimals, or "None" if unknown."""
    if value is None:
        return "None"
    return f"{value:.4f}"


class CashFlows:
    """A list of cash flows, each one an amount paid at a maturity.

    Attributes
    ----------
    maturities : list of times from today, in years
    amounts : list of amounts in currency, one for each maturity; money paid
        out is negative and money received is positive
    """

    def __init__(self):
        """Create an empty list of cash flows."""
        self.maturities = []
        self.amounts = []

    def __repr__(self):
        return f"CashFlows({len(self.maturities)} cash flows)"

    def add_cash_flow(self, maturity, amount):
        """Add one cash flow to the list.

        Parameters
        ----------
        maturity : time from today, in years; must not be negative
        amount : amount in currency (negative for money paid out)

        Raises ValueError if maturity is negative.
        """
        if maturity < 0:
            raise ValueError(f"maturity must not be negative, got {maturity}")
        self.maturities.append(maturity)
        self.amounts.append(amount)

    def get_cash_flow(self, maturity):
        """Return the amount at a maturity, or None if there is no cash flow then.

        The maturity must match exactly. If several cash flows share the
        maturity (as in a Portfolio), only the first one is returned. Use
        get_cash_flows() to see all of them.
        """
        if maturity in self.maturities:
            # list.index gives the position of the first matching item
            return self.amounts[self.maturities.index(maturity)]
        return None

    def get_maturities(self):
        """Return a copy of the list of maturities, in years."""
        return list(self.maturities)

    def get_amounts(self):
        """Return a copy of the list of amounts."""
        return list(self.amounts)

    def get_cash_flows(self):
        """Return all cash flows as a list of (maturity, amount) pairs, in the order added."""
        return list(zip(self.maturities, self.amounts))

    def clear_cash_flows(self):
        """Remove every cash flow from the list."""
        self.maturities = []
        self.amounts = []

    def set_cash_flows(self):
        """Rebuild the cash flow list. A plain list has nothing to rebuild.

        Child classes override this: a bank bill, a bond and a portfolio each
        know how to build their own cash flows. It is here so that any
        CashFlows object can be passed where an instrument is expected.
        """
        return None


class Bank_bill(CashFlows):
    """A bank bill: pay the price today, receive the face value at maturity.

    The yield is a simple interest rate: price = face_value / (1 + ytm * maturity).
    Give days and the maturity is days / 365 (an actual/365 basis).

    This class has two names. Bank_bill is the name it was first written with,
    and older code and the labs use it. BankBill is the preferred name for new
    code. Both are the same class.

    Parameters
    ----------
    face_value : amount repaid at maturity, in currency; must be positive
    maturity : time to maturity in years; must be positive; ignored if days is given
    ytm : yield to maturity, a simple interest rate as a decimal (0.05 is 5%)
    price : price paid today, in currency
    days : days to maturity; if given, maturity is set to days / 365

    Give a yield or a price and the other one is calculated:

    - ytm only: the price is calculated from the yield.
    - price only: the yield is calculated from the price.
    - neither: the bill is at par, with a yield of 0 and a price equal to the
      face value.
    - both: they are stored exactly as given and are not checked against each
      other, so it is up to you that they agree.

    The bill remembers whether you quoted a yield or a price, and keeps that
    fixed when you change anything else. After set_ytm, changing the maturity
    or face value recalculates the price. After set_price it recalculates the
    yield. If both were given, or you assign to bill.ytm or bill.price
    directly, the setters leave both alone.

    The cash flow list is built for you and rebuilt whenever a setter is
    called: (0, -price) and (maturity, face_value).

    Attributes
    ----------
    face_value, maturity, ytm, price : as above
    days : the number of days given, or None if the maturity was given in years

    Raises ValueError if face_value or the maturity is not positive.
    """

    def __init__(self, face_value=100, maturity=0.25, ytm=None, price=None, days=None):
        super().__init__()
        if days is not None:
            maturity = days / 365
        if face_value <= 0:
            raise ValueError(f"face_value must be positive, got {face_value}")
        if maturity <= 0:
            raise ValueError(f"maturity must be positive, got {maturity}")
        self.face_value = face_value
        self.maturity = maturity
        self.days = days
        if ytm is not None and price is not None:
            self.ytm = ytm
            self.price = price
            self._quote = "as given"
        elif price is not None:
            self.price = price
            self.ytm = self._ytm_from_price(price)
            self._quote = "price"
        elif ytm is not None:
            self.ytm = ytm
            self.price = self._price_from_ytm(ytm)
            self._quote = "ytm"
        else:
            self.ytm = 0.0
            self.price = face_value
            self._quote = "par"
        self._written = (self.ytm, self.price)
        self._build_cash_flows()

    def __repr__(self):
        name = type(self).__name__
        if type(self) is Bank_bill:
            # The class itself prints under its preferred name
            name = "BankBill"
        return (
            f"{name}(face_value={self.face_value}, maturity={_format_number(self.maturity)}, "
            f"ytm={_format_percent(self.ytm)}, price={_format_number(self.price)})"
        )

    # Private helpers. The constructor and the setters call only these, never
    # the public set_ methods, so a child class can override any public method
    # without breaking its parent.

    def _price_from_ytm(self, ytm):
        """Return the price at a simple yield."""
        growth = 1 + ytm * self.maturity
        if growth <= 0:
            raise ValueError(f"a yield of {ytm} is too negative for a maturity of {self.maturity}")
        return self.face_value / growth

    def _ytm_from_price(self, price):
        """Return the simple yield at a price."""
        if price <= 0:
            raise ValueError(f"price must be positive, got {price}")
        return (self.face_value / price - 1) / self.maturity

    def _build_cash_flows(self):
        """Write the two cash flows of the bill straight into the lists."""
        if self.price is None:
            self.maturities = []
            self.amounts = []
        else:
            self.maturities = [0, self.maturity]
            self.amounts = [-self.price, self.face_value]

    def _reprice(self):
        """Recalculate whatever was not quoted, then rebuild the cash flows.

        If ytm or price is no longer the value this class last wrote (a child
        class or a direct assignment changed it), both are left as they are.
        """
        if (self.ytm, self.price) != getattr(self, "_written", None):
            self._quote = "as given"
        if self._quote == "par":
            self.ytm = 0.0
            self.price = self.face_value
        elif self._quote == "ytm":
            self.price = self._price_from_ytm(self.ytm)
        elif self._quote == "price":
            self.ytm = self._ytm_from_price(self.price)
        self._written = (self.ytm, self.price)
        self._build_cash_flows()

    # Public methods

    def set_ytm(self, ytm):
        """Quote the bill by yield (simple interest, a decimal) and calculate the price."""
        price = self._price_from_ytm(ytm)
        self.ytm = ytm
        self.price = price
        self._quote = "ytm"
        self._written = (self.ytm, self.price)
        self._build_cash_flows()

    def set_price(self, price):
        """Quote the bill by price and calculate the yield (simple interest).

        Raises ValueError if price is not positive.
        """
        ytm = self._ytm_from_price(price)
        self.price = price
        self.ytm = ytm
        self._quote = "price"
        self._written = (self.ytm, self.price)
        self._build_cash_flows()

    def set_face_value(self, face_value):
        """Set the face value, then recalculate whatever was not quoted.

        Raises ValueError if face_value is not positive.
        """
        if face_value <= 0:
            raise ValueError(f"face_value must be positive, got {face_value}")
        self.face_value = face_value
        self._reprice()

    def set_maturity(self, maturity):
        """Set the maturity in years, then recalculate whatever was not quoted.

        The days attribute becomes None. Raises ValueError if maturity is not positive.
        """
        if maturity <= 0:
            raise ValueError(f"maturity must be positive, got {maturity}")
        self.maturity = maturity
        self.days = None
        self._reprice()

    def set_days(self, days):
        """Set the maturity as a number of days (maturity = days / 365), then recalculate.

        Raises ValueError if days is not positive.
        """
        if days <= 0:
            raise ValueError(f"days must be positive, got {days}")
        self.maturity = days / 365
        self.days = days
        self._reprice()

    def get_price(self):
        """Return the price. Kept for older code; in new code read the attribute."""
        return self.price

    def get_face_value(self):
        """Return the face value. Kept for older code; in new code read the attribute."""
        return self.face_value

    def get_maturity(self):
        """Return the maturity in years. Kept for older code; in new code read the attribute."""
        return self.maturity

    def get_ytm(self):
        """Return the yield. Kept for older code; in new code read the attribute."""
        return self.ytm

    def set_cash_flows(self):
        """Rebuild the cash flow list: the price out today, the face value back at maturity.

        This overrides CashFlows.set_cash_flows. The list is already rebuilt
        whenever the bill changes, so you rarely need to call this; calling it
        again is harmless and never doubles the cash flows up.
        """
        self._build_cash_flows()


# PEP 8, Python's style guide, writes class names in CapWords. This class was
# first written as Bank_bill, and the labs and older code use that name, so
# it stays. BankBill is a second name for the same class: use it in new code.
BankBill = Bank_bill


class Bond(CashFlows):
    """A coupon bond valued on a coupon date.

    The yield is compounded at the coupon frequency: the price is the sum of
    each future cash flow divided by (1 + ytm / frequency) ** k, where k is
    the number of coupon periods until it is paid.

    Parameters
    ----------
    face_value : amount repaid at maturity, in currency; must be positive
    maturity : time to maturity in years; maturity * frequency must be a whole
        number of coupon periods, so 1.5 years is fine for a semi-annual bond
    coupon : annual coupon RATE as a decimal (0.05 for 5%), not a dollar amount
    frequency : coupons per year, a positive whole number. The default is 4
        (kept for older code); always pass it, for example 2 for half-yearly
    ytm : yield to maturity as a decimal, compounded `frequency` times a year
    price : price paid today, in currency

    Give a yield or a price and the other one is calculated:

    - ytm only: the price is calculated from the yield.
    - price only: the yield is found numerically with scipy.optimize.brentq.
      If no yield between -90% and 1000% gives that price, the price is kept
      and ytm is None.
    - neither: the bond is at par, with a price equal to the face value and a
      yield equal to the coupon rate.
    - both: they are stored exactly as given and are not checked against each
      other, so it is up to you that they agree.

    The bond remembers whether you quoted a yield or a price, and keeps that
    fixed when you change anything else. After set_ytm, changing the face
    value, maturity, coupon or frequency recalculates the price. After
    set_price it recalculates the yield. If both were given, or you assign to
    bond.ytm or bond.price directly, the setters leave both alone.

    If a setter leaves maturity * frequency not a whole number (for example
    part way through changing both), the calculated quantity becomes None and
    the cash flow list is emptied until a later setter makes the bond whole.

    The cash flow list is built for you and rebuilt whenever a setter is
    called: (0, -price), a coupon each period, and the last coupon with the
    face value at maturity.

    Attributes
    ----------
    face_value, maturity, coupon, frequency, ytm, price : as above

    Raises ValueError if coupon is 1 or more or negative, if face_value is not
    positive, if frequency is not a positive whole number, or if
    maturity * frequency is not a whole number of periods.
    """

    def __init__(self, face_value=100, maturity=3, coupon=0, frequency=4, ytm=None, price=None):
        super().__init__()
        self._check_coupon(coupon)
        if face_value <= 0:
            raise ValueError(f"face_value must be positive, got {face_value}")
        self._check_frequency(frequency)
        self.face_value = face_value
        self.maturity = maturity
        self.coupon = coupon
        self.frequency = frequency
        self._number_of_periods()
        if ytm is not None and price is not None:
            self.ytm = ytm
            self.price = price
            self._quote = "as given"
        elif price is not None:
            self.price = price
            self.ytm = self._ytm_from_price_or_none(price)
            self._quote = "price"
        elif ytm is not None:
            self.ytm = ytm
            self.price = self._price_from_ytm(ytm)
            self._quote = "ytm"
        else:
            self.ytm = coupon
            self.price = face_value
            self._quote = "par"
        self._written = (self.ytm, self.price)
        self._build_cash_flows()

    def __repr__(self):
        return (
            f"{type(self).__name__}(face_value={self.face_value}, maturity={self.maturity}, "
            f"coupon={_format_percent(self.coupon)}, frequency={self.frequency}, "
            f"ytm={_format_percent(self.ytm)}, price={_format_number(self.price)})"
        )

    # Private helpers. The constructor and the setters call only these, never
    # the public set_ methods, so a child class can override any public method
    # without breaking its parent.

    def _check_frequency(self, frequency):
        """Raise ValueError unless frequency is a positive whole number."""
        if frequency <= 0 or frequency != round(frequency):
            raise ValueError(
                f"frequency must be a positive whole number of coupons a year, got {frequency}"
            )

    def _check_coupon(self, coupon):
        """Raise ValueError unless coupon looks like a rate written as a decimal."""
        if coupon >= 1 or coupon < 0:
            raise ValueError(
                f"coupon is a rate written as a decimal (0.05 for 5%), "
                f"not a dollar amount: got {coupon}"
            )

    def _periods_are_whole(self):
        """Return True if maturity * frequency is a whole number of periods, at least 1."""
        periods = self.maturity * self.frequency
        return round(periods) >= 1 and abs(periods - round(periods)) <= 1e-9

    def _number_of_periods(self):
        """Return the number of coupon periods to maturity, which must be whole."""
        if not self._periods_are_whole():
            raise ValueError(
                f"maturity * frequency must be a whole number of coupon periods, "
                f"but {self.maturity} * {self.frequency} = {self.maturity * self.frequency}"
            )
        return round(self.maturity * self.frequency)

    def _future_cash_flows(self):
        """Return the coupons and the final payment as (maturity, amount) pairs."""
        n_periods = self._number_of_periods()
        coupon_payment = self.face_value * self.coupon / self.frequency
        flows = []
        for i in range(1, n_periods):
            flows.append((i / self.frequency, coupon_payment))
        flows.append((self.maturity, self.face_value + coupon_payment))
        return flows

    def _price_from_ytm(self, ytm):
        """Return the price at a yield compounded at the coupon frequency."""
        rate_per_period = ytm / self.frequency
        if 1 + rate_per_period <= 0:
            raise ValueError(
                f"a yield of {ytm} is too negative for a bond paying {self.frequency} times a year"
            )
        total = 0.0
        period = 0
        for maturity, amount in self._future_cash_flows():
            period += 1
            total += amount / (1 + rate_per_period) ** period
        return total

    def _ytm_from_price(self, price):
        """Return the yield at which the bond has this price, found with brentq."""
        if price <= 0:
            raise ValueError(f"price must be positive, got {price}")
        self._number_of_periods()
        low = -0.9
        high = 10.0

        def price_gap(ytm):
            return self._price_from_ytm(ytm) - price

        # brentq needs two yields whose gaps have opposite signs (a bracket)
        if price_gap(low) < 0 or price_gap(high) > 0:
            raise ValueError(f"no yield between {low:.0%} and {high:.0%} gives a price of {price}")
        return float(brentq(price_gap, low, high, xtol=1e-12))

    def _ytm_from_price_or_none(self, price):
        """Return the yield at a price, or None if there is none to find."""
        if price is None or not self._periods_are_whole():
            return None
        try:
            return self._ytm_from_price(price)
        except ValueError:
            return None

    def _build_cash_flows(self):
        """Write the bond's cash flows straight into the lists.

        The lists are left empty if the price is unknown or maturity * frequency
        is not a whole number of periods.
        """
        maturities = []
        amounts = []
        if self.price is not None and self._periods_are_whole():
            maturities.append(0)
            amounts.append(-self.price)
            for maturity, amount in self._future_cash_flows():
                maturities.append(maturity)
                amounts.append(amount)
        self.maturities = maturities
        self.amounts = amounts

    def _reprice(self):
        """Recalculate whatever was not quoted, then rebuild the cash flows.

        If ytm or price is no longer the value this class last wrote (a child
        class or a direct assignment changed it), both are left as they are.
        While maturity * frequency is not whole, the calculated quantity is None.
        """
        if (self.ytm, self.price) != getattr(self, "_written", None):
            self._quote = "as given"
        if self._quote == "par":
            self.ytm = self.coupon
            self.price = self.face_value
        elif self._quote == "ytm":
            if self._periods_are_whole():
                self.price = self._price_from_ytm(self.ytm)
            else:
                self.price = None
        elif self._quote == "price":
            self.ytm = self._ytm_from_price_or_none(self.price)
        self._written = (self.ytm, self.price)
        self._build_cash_flows()

    # Public methods

    def coupon_payment(self):
        """Return the coupon paid each period, in currency: face_value * coupon / frequency."""
        return self.face_value * self.coupon / self.frequency

    def set_ytm(self, ytm):
        """Quote the bond by yield and calculate the price.

        ytm is a decimal, compounded at the coupon frequency. The price is the
        sum of each future cash flow discounted at ytm / frequency per period,
        so a zero or negative yield needs no special case.
        """
        price = self._price_from_ytm(ytm)
        self.ytm = ytm
        self.price = price
        self._quote = "ytm"
        self._written = (self.ytm, self.price)
        self._build_cash_flows()

    def set_price(self, price):
        """Quote the bond by price and solve for the yield with scipy.optimize.brentq.

        The price is stored exactly as given. Raises ValueError if price is
        not positive or no yield between -90% and 1000% gives that price.
        """
        ytm = self._ytm_from_price(price)
        self.price = price
        self.ytm = ytm
        self._quote = "price"
        self._written = (self.ytm, self.price)
        self._build_cash_flows()

    def set_face_value(self, face_value):
        """Set the face value, then recalculate whatever was not quoted.

        Raises ValueError if face_value is not positive.
        """
        if face_value <= 0:
            raise ValueError(f"face_value must be positive, got {face_value}")
        self.face_value = face_value
        self._reprice()

    def set_maturity(self, maturity):
        """Set the maturity in years, then recalculate whatever was not quoted."""
        self.maturity = maturity
        self._reprice()

    def set_coupon(self, coupon):
        """Set the annual coupon rate (a decimal), then recalculate whatever was not quoted.

        Raises ValueError if coupon is 1 or more or negative.
        """
        self._check_coupon(coupon)
        self.coupon = coupon
        self._reprice()

    def set_frequency(self, frequency):
        """Set the number of coupons per year, then recalculate whatever was not quoted.

        Raises ValueError if frequency is not a positive whole number.
        """
        self._check_frequency(frequency)
        self.frequency = frequency
        self._reprice()

    def get_price(self):
        """Return the price. Kept for older code; in new code read the attribute."""
        return self.price

    def get_face_value(self):
        """Return the face value. Kept for older code; in new code read the attribute."""
        return self.face_value

    def get_maturity(self):
        """Return the maturity in years. Kept for older code; in new code read the attribute."""
        return self.maturity

    def get_coupon_rate(self):
        """Return the coupon rate. Kept for older code; in new code read the attribute."""
        return self.coupon

    def get_frequency(self):
        """Return the coupons per year. Kept for older code; in new code read the attribute."""
        return self.frequency

    def get_ytm(self):
        """Return the yield. Kept for older code; in new code read the attribute."""
        return self.ytm

    def set_cash_flows(self):
        """Rebuild the cash flow list: the price out today, then coupons, then face value.

        This overrides CashFlows.set_cash_flows. The list is already rebuilt
        whenever the bond changes, so you rarely need to call this; calling it
        again is harmless and never doubles the cash flows up.

        Raises ValueError if the price is unknown or maturity * frequency is
        not a whole number of periods.
        """
        self._number_of_periods()
        if self.price is None:
            raise ValueError("the bond has no price yet: call set_ytm() or set_price() first")
        self._build_cash_flows()


class Portfolio(CashFlows):
    """A collection of bank bills and bonds.

    A Portfolio is a CashFlows object (it inherits) and it has instruments (two
    lists). Its own cash flow list is a copy of every cash flow of every
    instrument, bonds first and then bank bills. Cash flows on the same date
    are not netted, so a maturity can appear more than once (time 0 appears
    once per instrument).

    The list is rebuilt each time an instrument is added. If you change an
    instrument after adding it, call set_cash_flows() to bring the list up to
    date.

    Attributes
    ----------
    bonds : list of the bonds, in the order added
    bank_bills : list of the bank bills, in the order added
    """

    def __init__(self):
        """Create an empty portfolio."""
        super().__init__()
        self.bonds = []
        self.bank_bills = []

    def __repr__(self):
        return f"Portfolio({len(self.bank_bills)} bank bills, {len(self.bonds)} bonds)"

    def _build_cash_flows(self):
        """Copy every cash flow of every instrument straight into the lists."""
        maturities = []
        amounts = []
        for instrument in self.bonds + self.bank_bills:
            for maturity, amount in instrument.get_cash_flows():
                maturities.append(maturity)
                amounts.append(amount)
        self.maturities = maturities
        self.amounts = amounts

    def add_bond(self, bond):
        """Add a bond and rebuild the portfolio's cash flow list."""
        self.bonds.append(bond)
        self._build_cash_flows()

    def add_bank_bill(self, bank_bill):
        """Add a bank bill and rebuild the portfolio's cash flow list."""
        self.bank_bills.append(bank_bill)
        self._build_cash_flows()

    def add_instrument(self, instrument):
        """Add a bank bill or a bond, whichever it is, and rebuild the cash flow list.

        Raises TypeError if instrument is neither a bank bill nor a bond.
        """
        if isinstance(instrument, Bank_bill):
            self.bank_bills.append(instrument)
        elif isinstance(instrument, Bond):
            self.bonds.append(instrument)
        else:
            raise TypeError(
                f"a Portfolio holds BankBill and Bond objects, got {type(instrument).__name__}"
            )
        self._build_cash_flows()

    def get_bonds(self):
        """Return the list of bonds."""
        return self.bonds

    def get_bank_bills(self):
        """Return the list of bank bills."""
        return self.bank_bills

    def get_instruments(self):
        """Return one list of every instrument: bank bills first, then bonds, in the order added."""
        return self.bank_bills + self.bonds

    def total_value(self):
        """Return the sum of the prices of every instrument, in currency."""
        total = 0.0
        for instrument in self.bank_bills + self.bonds:
            total += instrument.price
        return total

    def set_cash_flows(self):
        """Rebuild the cash flow list from the cash flows of every instrument.

        This overrides CashFlows.set_cash_flows. Call it again if you change
        an instrument after adding it. The old list is replaced, so cash flows
        are never doubled up.
        """
        self._build_cash_flows()
