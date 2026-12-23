"""Zero curves: ZeroCurve, the exp_interp helper, and the bootstrapped YieldCurve.

Time is measured in years from today. Zero rates are continuously compounded.
"""

import bisect
import math

import numpy as np


class ZeroCurve:
    """A zero curve held as four parallel lists, kept sorted by maturity.

    - maturities: the nodes of the curve, in years
    - zero_rates: the continuously compounded zero rate at each node
    - AtMats: the amount at maturity of 1 invested today, exp(rate * maturity)
    - discount_factors: the value today of 1 paid at each node, 1 / AtMat

    Rules the curve follows:

    - Today is always on the curve. A new curve already holds the node at
      maturity 0 with a discount factor of 1, because cash paid today is worth
      its face amount. A zero rate is not defined at maturity 0 itself, so the
      rate stored there is the zero rate of the first node after it.
    - Nodes can be added in any order. Adding a maturity that is already on the
      curve replaces that node.
    - Between two nodes, discount factors are interpolated with exp_interp.
      Between today and the first node this gives a flat zero rate, equal to
      the first node's rate.
    - Beyond the last node the curve has no information, so the get_ methods
      and npv raise a ValueError there.
    """

    def __init__(self):
        # Every curve starts with today's node: maturity 0, discount factor 1
        self.maturities = [0]
        self.zero_rates = [0.0]
        self.AtMats = [1.0]
        self.discount_factors = [1.0]

    def _add_node(self, maturity, zero_rate, discount_factor):
        """Insert a node in maturity order, replacing any node already there."""
        if maturity < 0:
            raise ValueError(f"maturity must not be negative, got {maturity}")
        if maturity == 0:
            # Today's node is fixed at a discount factor of 1 and cannot be moved
            if not math.isclose(discount_factor, 1.0):
                raise ValueError("the discount factor at maturity 0 must be 1")
            return
        if maturity in self.maturities:
            index = self.maturities.index(maturity)
            self.zero_rates[index] = zero_rate
            self.AtMats[index] = 1 / discount_factor
            self.discount_factors[index] = discount_factor
        else:
            index = bisect.bisect(self.maturities, maturity)
            self.maturities.insert(index, maturity)
            self.zero_rates.insert(index, zero_rate)
            self.AtMats.insert(index, 1 / discount_factor)
            self.discount_factors.insert(index, discount_factor)
        # The rate shown at maturity 0 is the rate of the first node after it
        self.zero_rates[0] = self.zero_rates[1]

    def add_zero_rate(self, maturity, zero_rate):
        """Add a node from a continuously compounded zero rate."""
        self._add_node(maturity, zero_rate, math.exp(-zero_rate * maturity))

    def add_discount_factor(self, maturity, discount_factor):
        """Add a node from a discount factor."""
        if discount_factor <= 0:
            raise ValueError(f"a discount factor must be positive, got {discount_factor}")
        if maturity == 0:
            self._add_node(maturity, 0.0, discount_factor)
        else:
            self._add_node(maturity, math.log(1 / discount_factor) / maturity, discount_factor)

    def _lookup(self, values, maturity):
        """Return the value at a maturity, interpolating between nodes if needed."""
        if maturity in self.maturities:
            return float(values[self.maturities.index(maturity)])
        if maturity < 0 or maturity > self.maturities[-1]:
            raise ValueError(
                f"maturity {maturity} is outside the curve, which runs from 0 to "
                f"{self.maturities[-1]} years. Add a node at or beyond {maturity} first."
            )
        return exp_interp(self.maturities, values, maturity)

    def get_AtMat(self, maturity):
        """Return the amount at maturity of 1 invested today."""
        return self._lookup(self.AtMats, maturity)

    def get_discount_factor(self, maturity):
        """Return the value today of 1 paid at the maturity."""
        return self._lookup(self.discount_factors, maturity)

    def get_zero_rate(self, maturity):
        """Return the continuously compounded zero rate for the maturity.

        At maturity 0 this is the zero rate of the first node (see the class
        rules above).
        """
        if len(self.maturities) == 1:
            raise ValueError("the curve has no nodes yet, so it has no zero rates")
        if maturity in self.maturities:
            return float(self.zero_rates[self.maturities.index(maturity)])
        return math.log(self.get_AtMat(maturity)) / maturity

    def get_zero_curve(self):
        """Return the nodes as two lists: the maturities and their discount factors."""
        return self.maturities, self.discount_factors

    def npv(self, cash_flows):
        """Return the net present value of a CashFlows object on this curve.

        Every (maturity, amount) pair is discounted, so cash flows that share a
        date are all counted.
        """
        total = 0.0
        for maturity, amount in cash_flows.get_cash_flows():
            total += amount * self.get_discount_factor(maturity)
        return total


def exp_interp(xs, ys, x):
    """
    Interpolate a single point between two known points, holding the
    continuously compounded rate constant between them (log-linear in y).

    Parameters:
    xs (list or np.array): x values in strictly increasing order.
    ys (list or np.array): Positive y values, one for each x.
    x (float): The x value to interpolate. It must lie between xs[0] and xs[-1].

    Returns:
    float: Interpolated y value.

    Raises:
    ValueError: if xs is not strictly increasing, has fewer than two points,
    or x is outside the range of xs.
    """
    xs = np.array(xs, dtype=float)
    ys = np.array(ys, dtype=float)

    if len(xs) < 2 or len(xs) != len(ys):
        raise ValueError("exp_interp needs at least two points, with one y for each x")
    if np.any(np.diff(xs) <= 0):
        raise ValueError("xs must be sorted in strictly increasing order")
    if x < xs[0] or x > xs[-1]:
        raise ValueError(f"x = {x} is outside the range {xs[0]} to {xs[-1]}")

    # Find the interval [x0, x1] where x0 <= x <= x1
    idx = np.searchsorted(xs, x, side="right") - 1
    idx = min(idx, len(xs) - 2)
    x0, x1 = xs[idx], xs[idx + 1]
    y0, y1 = ys[idx], ys[idx + 1]

    # Calculate the continuously compounded rate between the two points
    rate = (np.log(y1) - np.log(y0)) / (x1 - x0)

    # Interpolate the y value for the given x
    y = y0 * np.exp(rate * (x - x0))

    return float(y)


class YieldCurve(ZeroCurve):
    """A ZeroCurve that can build itself from the prices of bills and bonds."""

    def __init__(self):
        super().__init__()
        self.portfolio = None

    def set_constituent_portfolio(self, portfolio):
        """Set the Portfolio of bank bills and bonds that bootstrap() will use."""
        self.portfolio = portfolio

    def bootstrap(self):
        """Build the curve from the constituent portfolio.

        The curve is emptied first, so calling bootstrap() again rebuilds it.
        Instruments are taken in order of maturity, whatever order they were
        added to the portfolio in:

        - a bank bill gives its discount factor directly: price / face value;
        - a bond gives the discount factor at its maturity, once the value of
          its earlier cash flows has been taken off its price.

        Each bond may therefore reach only one new maturity: all its earlier
        cash flow dates must already be covered by the curve. A ValueError
        naming the problem is raised if a bond has a cash flow beyond the
        curve, if two instruments share a maturity, or if a bond has no cash
        flows because set_cash_flows() was not called on it.
        """
        if self.portfolio is None:
            raise ValueError(
                "no portfolio set: call set_constituent_portfolio() before bootstrap()"
            )

        # Start again from an empty curve (today's node only)
        ZeroCurve.__init__(self)

        instruments = []
        for bill in self.portfolio.get_bank_bills():
            instruments.append((bill.get_maturity(), "bill", bill))
        for bond in self.portfolio.get_bonds():
            instruments.append((bond.get_maturity(), "bond", bond))
        instruments.sort(key=lambda item: item[0])

        for maturity, kind, instrument in instruments:
            if maturity <= 0:
                raise ValueError(f"cannot bootstrap an instrument with maturity {maturity}")
            if maturity in self.maturities:
                raise ValueError(
                    f"two instruments mature at {maturity} years: "
                    f"the bootstrap needs one instrument for each maturity"
                )
            if kind == "bill":
                discount_factor = instrument.get_price() / instrument.get_face_value()
            else:
                discount_factor = self._bond_discount_factor(instrument)
            self.add_discount_factor(maturity, discount_factor)

    def _bond_discount_factor(self, bond):
        """Return the discount factor at a bond's maturity implied by its price."""
        maturity = bond.get_maturity()
        future_flows = sorted(flow for flow in bond.get_cash_flows() if flow[0] > 0)
        if not future_flows:
            raise ValueError(
                f"the bond maturing at {maturity} years has no cash flows: "
                f"call set_cash_flows() on it first"
            )
        last_node = self.maturities[-1]
        # Value the cash flows before the final one on the curve built so far
        pv = 0.0
        for date, amount in future_flows[:-1]:
            if date > last_node:
                raise ValueError(
                    f"cannot bootstrap the bond maturing at {maturity} years: its cash flow "
                    f"at {date} years is beyond the last curve node ({last_node} years). "
                    f"Add an instrument that matures at {date} years."
                )
            pv += amount * self.get_discount_factor(date)
        final_amount = future_flows[-1][1]
        return (bond.get_price() - pv) / final_amount
