"""Zero curves: the exp_interp function, ZeroCurve, the bootstrapped YieldCurve,
and functions that measure interest-rate risk on a curve.

The classes in this module are taught in notebooks 5 to 7 of FM_yield_curve.
Import them from a notebook in the same folder with:

    from curve_classes_and_functions import ZeroCurve, YieldCurve, exp_interp

Conventions: time is measured in years from today; zero rates and forward
rates are continuously compounded decimals per year (0.05 is 5%); a discount
factor is the value today of 1 paid at a maturity.
"""

import bisect
import csv
import math

# NumPy is used by exp_interp when it is given several x values at once. The
# name np has always been part of this module, and older code that writes
# "from curve_classes_and_functions import *" may rely on it, so it stays.
import numpy as np


def _interpolate_one(xs, ys, x):
    """Interpolate one point log-linearly. xs and ys are already checked lists of floats."""
    if x < xs[0] or x > xs[-1]:
        raise ValueError(f"x = {x} is outside the range {xs[0]} to {xs[-1]}")
    # Find the interval [xs[index], xs[index + 1]] that holds x
    index = bisect.bisect_right(xs, x) - 1
    index = min(index, len(xs) - 2)
    x0 = xs[index]
    x1 = xs[index + 1]
    y0 = ys[index]
    y1 = ys[index + 1]
    # The continuously compounded rate of change between the two points
    rate = (math.log(y1) - math.log(y0)) / (x1 - x0)
    return y0 * math.exp(rate * (x - x0))


def exp_interp(xs, ys, x):
    """Interpolate between known points, log-linearly in y.

    Between two neighbouring points the value changes at a constant
    continuously compounded rate: y = y0 * exp(rate * (x - x0)). Used on
    discount factors, this holds the forward rate constant between two nodes.

    Parameters
    ----------
    xs : list of x values (maturities in years) in strictly increasing order
    ys : list of positive y values (discount or accumulation factors), one for each x
    x : the x value to interpolate at; it must lie between xs[0] and xs[-1].
        A list, tuple, NumPy array or pandas Series of x values is also accepted.

    Returns
    -------
    The interpolated y value as a float. If x holds several values, a NumPy
    array with one interpolated value for each.

    Raises ValueError if there are fewer than two points, if xs and ys differ
    in length, if xs is not strictly increasing, if any y is not positive, or
    if x is outside the range of xs. There is no extrapolation.
    """
    xs = [float(value) for value in xs]
    ys = [float(value) for value in ys]
    if len(xs) < 2 or len(xs) != len(ys):
        raise ValueError("exp_interp needs at least two points, with one y for each x")
    for left, right in zip(xs[:-1], xs[1:]):
        if right <= left:
            raise ValueError("xs must be sorted in strictly increasing order")
    for value in ys:
        if value <= 0:
            raise ValueError(f"every y must be positive, got {value}")

    if isinstance(x, (list, tuple)) or getattr(x, "ndim", 0) > 0:
        # Several x values: interpolate each in turn and return an array
        points = np.asarray(x, dtype=float)
        results = [_interpolate_one(xs, ys, float(point)) for point in points.ravel()]
        return np.array(results).reshape(points.shape)

    return _interpolate_one(xs, ys, float(x))


def _format_years(years):
    """Return a time in years as text for a message: "1 year", "2.5 years", "0.493151 years"."""
    if years == 1:
        return "1 year"
    return f"{years:g} years"


def _cash_flow_pairs(cash_flows):
    """Return the (maturity, amount) pairs of a cash flow object.

    Any CashFlows object has get_cash_flows(). Objects written for older
    versions of this module may have only get_maturities() and
    get_cash_flow(maturity); those are still accepted.
    """
    if hasattr(cash_flows, "get_cash_flows"):
        return list(cash_flows.get_cash_flows())
    if hasattr(cash_flows, "get_maturities") and hasattr(cash_flows, "get_cash_flow"):
        pairs = []
        for maturity in cash_flows.get_maturities():
            pairs.append((maturity, cash_flows.get_cash_flow(maturity)))
        return pairs
    raise TypeError(
        f"expected a CashFlows object (something with get_cash_flows()), "
        f"got {type(cash_flows).__name__}"
    )


class ZeroCurve:
    """A zero curve: discount factors and zero rates at a set of maturities (nodes).

    Rules the curve follows:

    - Today is always on the curve. A new curve already holds the node at
      maturity 0 with a discount factor of 1, because cash paid today is worth
      its face amount. A zero rate is not defined at maturity 0 itself, so the
      rate stored there is the zero rate of the first node after it.
    - Nodes can be added in any order. Adding a maturity that is already on the
      curve replaces that node.
    - Between two nodes, discount factors are interpolated with exp_interp,
      which holds the forward rate constant between the nodes. Between today
      and the first node this gives a flat zero rate, equal to the first
      node's rate.
    - Beyond the last node the curve has no information, so every method
      raises a ValueError there. The curve never extrapolates.

    Attributes (four parallel lists, kept sorted by maturity, each starting
    with the time-0 node)
    ----------
    maturities : the nodes of the curve, in years
    zero_rates : the continuously compounded zero rate at each node, a decimal
    AtMats : the accumulation factor at each node, exp(zero_rate * maturity).
        "AtMat" (amount at maturity) is this repository's older name for it
    discount_factors : the value today of 1 paid at each node, 1 / AtMat
    """

    def __init__(self):
        """Create a curve that holds only today's node: maturity 0, discount factor 1."""
        self._reset()

    def __repr__(self):
        count = len(self.maturities) - 1
        if count == 0:
            return f"{type(self).__name__}(0 nodes)"
        return f"{type(self).__name__}({count} nodes, last at {self.maturities[-1]:g} years)"

    # Private helpers. The public add_ methods and bootstrap() call only
    # these, so a child class can override any public method that changes the
    # curve without breaking its parent.

    def _reset(self):
        """Empty the curve, leaving only today's node."""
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
                raise ValueError(
                    f"the discount factor at maturity 0 must be 1, got {discount_factor}"
                )
            return
        if maturity in self.maturities:
            # list.index gives the position of the matching node
            index = self.maturities.index(maturity)
            self.zero_rates[index] = zero_rate
            self.AtMats[index] = 1 / discount_factor
            self.discount_factors[index] = discount_factor
        else:
            # bisect finds the position that keeps the list sorted
            index = bisect.bisect(self.maturities, maturity)
            self.maturities.insert(index, maturity)
            self.zero_rates.insert(index, zero_rate)
            self.AtMats.insert(index, 1 / discount_factor)
            self.discount_factors.insert(index, discount_factor)
        # The rate shown at maturity 0 is the rate of the first node after it
        self.zero_rates[0] = self.zero_rates[1]

    def _add_zero_rate_node(self, maturity, zero_rate):
        """Add a node from a continuously compounded zero rate."""
        self._add_node(maturity, zero_rate, math.exp(-zero_rate * maturity))

    def _add_discount_factor_node(self, maturity, discount_factor):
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

    # Building the curve

    def add_zero_rate(self, maturity, zero_rate):
        """Add a node from a continuously compounded zero rate.

        Parameters
        ----------
        maturity : time from today, in years
        zero_rate : continuously compounded zero rate, a decimal (0.045 is 4.5%)

        Nodes can be added in any order, and a maturity already on the curve
        is replaced. A maturity of 0 is accepted and ignored, because today's
        node is fixed. Raises ValueError if maturity is negative.
        """
        self._add_zero_rate_node(maturity, zero_rate)

    def add_discount_factor(self, maturity, discount_factor):
        """Add a node from a discount factor.

        Parameters
        ----------
        maturity : time from today, in years
        discount_factor : value today of 1 paid at the maturity; must be positive

        Raises ValueError if discount_factor is not positive, if maturity is
        negative, or if maturity is 0 and the discount factor is not 1.
        """
        self._add_discount_factor_node(maturity, discount_factor)

    # Reading the curve

    def get_AtMat(self, maturity):
        """Return the accumulation factor: the value at the maturity of 1 invested today.

        This is the older name; get_accumulation_factor is the preferred name
        for the same calculation. Follows the same rules as get_discount_factor.
        """
        return self._lookup(self.AtMats, maturity)

    def get_accumulation_factor(self, maturity):
        """Return the accumulation factor: the value at the maturity of 1 invested today.

        It is 1 / discount factor. This is the preferred name; get_AtMat is
        the older name for the same thing.
        """
        return self.get_AtMat(maturity)

    def get_discount_factor(self, maturity):
        """Return the discount factor: the value today of 1 paid at the maturity.

        Parameters
        ----------
        maturity : time from today, in years, between 0 and the last node

        Returns
        -------
        A float: exactly 1.0 at maturity 0, the node's value at a node, and a
        log-linear interpolation between nodes.

        Raises ValueError if maturity is negative or beyond the last node.
        """
        return self._lookup(self.discount_factors, maturity)

    def get_zero_rate(self, maturity):
        """Return the continuously compounded zero rate for the maturity, a decimal.

        At maturity 0 this is the zero rate of the first node (see the class
        rules above). Raises ValueError if the curve has no nodes yet, or if
        maturity is negative or beyond the last node.
        """
        if len(self.maturities) == 1:
            raise ValueError("the curve has no nodes yet, so it has no zero rates")
        if maturity in self.maturities:
            return float(self.zero_rates[self.maturities.index(maturity)])
        return math.log(self.get_AtMat(maturity)) / maturity

    def get_forward_rate(self, start, end):
        """Return the continuously compounded forward rate between two future dates.

        forward = log(DF(start) / DF(end)) / (end - start)

        Parameters
        ----------
        start : start date, in years from today (0 for today)
        end : end date, in years from today; must be later than start

        Raises ValueError if end is not later than start, or if either date is
        outside the curve.
        """
        if end <= start:
            raise ValueError(f"end must be later than start, got start {start} and end {end}")
        discount_factor_start = self.get_discount_factor(start)
        discount_factor_end = self.get_discount_factor(end)
        return math.log(discount_factor_start / discount_factor_end) / (end - start)

    def get_zero_curve(self):
        """Return two lists: the maturities and their discount factors.

        Both lists include today's node (maturity 0, discount factor 1). Kept
        for older code; get_nodes() is easier to build a table from.
        """
        return self.maturities, self.discount_factors

    def get_nodes(self):
        """Return the nodes as a list of (maturity, zero_rate, discount_factor) tuples.

        Today's node is left out, so the list holds only the nodes that were added.
        """
        return list(zip(self.maturities[1:], self.zero_rates[1:], self.discount_factors[1:]))

    # Valuing cash flows

    def npv(self, cash_flows):
        """Return the net present value of a CashFlows object on this curve.

        Every (maturity, amount) pair is discounted and added up, including
        any cash flow at time 0. For a bill or a bond, whose list starts with
        the price paid (a negative amount at time 0), this is the value of
        what you receive minus the price: npv = pv - price.

        Raises ValueError if a cash flow falls beyond the last node.
        """
        total = 0.0
        for maturity, amount in _cash_flow_pairs(cash_flows):
            total += amount * self.get_discount_factor(maturity)
        return total

    def pv(self, cash_flows):
        """Return the present value of the future cash flows of a CashFlows object.

        Only cash flows with a maturity after today are counted, so for a bill
        or a bond this is the value of what the buyer receives.

        Raises ValueError if a cash flow falls beyond the last node.
        """
        total = 0.0
        for maturity, amount in _cash_flow_pairs(cash_flows):
            if maturity > 0:
                total += amount * self.get_discount_factor(maturity)
        return total

    def shifted(self, shift):
        """Return a new ZeroCurve with every zero rate moved by the same amount.

        Parameters
        ----------
        shift : the change in every node's zero rate, a decimal; 0.0001 is one
            basis point up, and a negative shift moves the curve down

        The new curve has the same node maturities (a parallel shift). This
        curve is not changed.
        """
        new_curve = ZeroCurve()
        for maturity, zero_rate in zip(self.maturities[1:], self.zero_rates[1:]):
            new_curve._add_zero_rate_node(maturity, zero_rate + shift)
        return new_curve


def dv01(curve, cash_flows):
    """Return the DV01 of some cash flows: the fall in value for a one basis point rise in rates.

    DV01 = (PV with every zero rate 0.0001 lower - PV with every zero rate 0.0001 higher) / 2

    Parameters
    ----------
    curve : a ZeroCurve
    cash_flows : a CashFlows object, such as a bill, a bond or a portfolio

    Returns
    -------
    The fall in present value, in currency, for a parallel rise of one basis
    point (0.01%) in continuously compounded zero rates. Positive for
    something that pays you money in the future.
    """
    basis_point = 0.0001
    value_down = curve.shifted(-basis_point).pv(cash_flows)
    value_up = curve.shifted(basis_point).pv(cash_flows)
    return (value_down - value_up) / 2


def curve_duration(curve, cash_flows):
    """Return the duration of some cash flows on a curve, in years.

    duration = DV01 / 0.0001 / PV

    This is the percentage fall in value for a one percentage point parallel
    rise in continuously compounded zero rates. For a single future payment it
    equals the time to the payment.

    Parameters
    ----------
    curve : a ZeroCurve
    cash_flows : a CashFlows object, such as a bill, a bond or a portfolio

    Raises ValueError if the present value is zero.
    """
    present_value = curve.pv(cash_flows)
    if present_value == 0:
        raise ValueError("the present value is 0, so duration is not defined")
    return dv01(curve, cash_flows) / 0.0001 / present_value


def zero_curve_from_csv(path):
    """Read a zero curve from a CSV file and return it as a ZeroCurve.

    Parameters
    ----------
    path : path to a CSV file with a header row and the columns
        maturity_years (years) and zero_rate (continuously compounded, a
        decimal). Other columns are ignored.

    Raises ValueError if either column is missing.
    """
    curve = ZeroCurve()
    with open(path, newline="") as file:
        reader = csv.DictReader(file)
        columns = reader.fieldnames or []
        for name in ("maturity_years", "zero_rate"):
            if name not in columns:
                raise ValueError(f"{path} has no column called {name}")
        for row in reader:
            curve._add_zero_rate_node(float(row["maturity_years"]), float(row["zero_rate"]))
    return curve


class YieldCurve(ZeroCurve):
    """A ZeroCurve that can build itself from the prices of bank bills and bonds.

    In the market "yield curve" usually means bond yields against maturity.
    This class holds a zero curve bootstrapped from such yields. The name is
    kept because other course code uses it.

    Attributes
    ----------
    portfolio : the Portfolio of instruments the curve is built from, or None
    """

    def __init__(self):
        """Create an empty curve with no portfolio set."""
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
          its earlier cash flows has been taken off its price:
          (price - PV of earlier flows) / final flow.

        Each bond may therefore reach only one new maturity: all its earlier
        cash flow dates must already be covered by the curve.

        Raises ValueError, naming the problem, if no portfolio is set, if an
        instrument has a maturity that is not positive, if two instruments
        share a maturity, or if a bond has a cash flow beyond the last node.
        """
        if self.portfolio is None:
            raise ValueError(
                "no portfolio set: call set_constituent_portfolio() before bootstrap()"
            )

        # Start again from an empty curve (today's node only)
        self._reset()

        # Each item starts with the maturity, so sorting the list sorts by
        # maturity. The position breaks ties without comparing instruments.
        instruments = []
        for bill in self.portfolio.get_bank_bills():
            instruments.append((bill.get_maturity(), len(instruments), "bill", bill))
        for bond in self.portfolio.get_bonds():
            instruments.append((bond.get_maturity(), len(instruments), "bond", bond))
        instruments.sort()

        for maturity, position, kind, instrument in instruments:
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
            self._add_discount_factor_node(maturity, discount_factor)

    def _bond_discount_factor(self, bond):
        """Return the discount factor at a bond's maturity implied by its price."""
        maturity = bond.get_maturity()
        future_flows = sorted(flow for flow in bond.get_cash_flows() if flow[0] > 0)
        if not future_flows:
            raise ValueError(
                f"the bond maturing at {_format_years(maturity)} has no future cash flows, "
                f"so it cannot be bootstrapped"
            )
        last_node = self.maturities[-1]
        # Value the cash flows before the final one on the curve built so far
        value_of_earlier_flows = 0.0
        for date, amount in future_flows[:-1]:
            if amount == 0:
                # Nothing is paid on this date (a zero-coupon bond), so no
                # discount factor is needed for it
                continue
            if date > last_node:
                raise ValueError(
                    f"cannot bootstrap the bond maturing at {_format_years(maturity)}: "
                    f"its cash flow at {_format_years(date)} is beyond the last curve node "
                    f"({_format_years(last_node)}). "
                    f"Add an instrument that matures at {_format_years(date)}."
                )
            value_of_earlier_flows += amount * self.get_discount_factor(date)
        final_amount = future_flows[-1][1]
        return (bond.get_price() - value_of_earlier_flows) / final_amount
