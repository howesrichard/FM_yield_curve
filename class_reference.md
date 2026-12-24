# Class reference for FM_yield_curve

This page is for looking things up. It is not a lesson: each class is built and explained in a
notebook, and this page only lists what the finished code in the three modules does.

| Class or module | Taught in |
|---|---|
| `rate_tools.py` | notebook 1, sections 2 to 7 and G1 to G4 |
| `CashFlows` | notebook 2, section 7 |
| `BankBill` | notebook 3, sections 1 and 2 |
| `Bond` | notebook 3, sections 3, 4 and G2 |
| `Portfolio` | notebook 3, section 6 |
| `exp_interp` | notebook 1, section 8 |
| `ZeroCurve` | notebook 4, sections 1 to 3 and G2 |
| `YieldCurve` | notebook 5, sections 4 and 5 |
| `dv01`, `curve_duration`, `zero_curve_from_csv` | notebook 6, sections 1 to 3 |

## The class diagram

![Class diagram](images/class_diagram.png)

Key: a **solid** arrow means "is a": the class at the tail inherits from the class at the head,
so the child points to its parent. A **dashed** arrow means "uses": the class at the tail holds
or takes objects of the class at the head.

So a `BankBill`, a `Bond` and a `Portfolio` are each a `CashFlows`; a `YieldCurve` is a
`ZeroCurve`; a `Portfolio` contains bills and bonds; a `YieldCurve` is built from a `Portfolio`
that you pass to it; and a `ZeroCurve` values any `CashFlows` object.

## The three modules

| Module | Contents | Imports |
|---|---|---|
| `rate_tools.py` | Ten functions for interest-rate arithmetic | `math` |
| `instrument_classes.py` | `CashFlows`, `BankBill` (written `class Bank_bill`), `Bond`, `Portfolio` | `scipy.optimize.brentq` |
| `curve_classes_and_functions.py` | `exp_interp`, `ZeroCurve`, `YieldCurve`, `dv01`, `curve_duration`, `zero_curve_from_csv` | `bisect`, `csv`, `math` (all in the standard library) and `numpy` (used only when `exp_interp` is given several `x` values at once) |

```python
import rate_tools
from instrument_classes import CashFlows, BankBill, Bond, Portfolio
from curve_classes_and_functions import ZeroCurve, YieldCurve, exp_interp
from curve_classes_and_functions import dv01, curve_duration, zero_curve_from_csv
```

Errors on bad input are `ValueError` with a message that names the offending value, except
where a `TypeError` is listed.

---

## `CashFlows`

A list of cash flows, each one an amount paid at a maturity. Every instrument is built on it.

Inherits from: nothing.

| Attribute | Meaning | Unit |
|---|---|---|
| `maturities` | times from today, one for each cash flow | years (list of numbers) |
| `amounts` | the amounts; money paid out is negative | currency (list of numbers) |

| Method | Returns | Errors |
|---|---|---|
| `CashFlows()` | an empty list of cash flows | |
| `add_cash_flow(maturity, amount)` | nothing; appends one cash flow | `ValueError` if `maturity < 0` |
| `get_cash_flow(maturity)` | the amount at exactly that maturity, or `None`. If several cash flows share the maturity, the first one | |
| `get_maturities()` | a copy of the list of maturities | |
| `get_amounts()` | a copy of the list of amounts | |
| `get_cash_flows()` | a list of `(maturity, amount)` tuples in the order added | |
| `clear_cash_flows()` | nothing; empties both lists | |
| `set_cash_flows()` | `None`; does nothing here. Child classes override it to rebuild their own cash flows | |
| `print(cash_flows)` | `CashFlows(3 cash flows)` | |

To change the cash flows of a child of `BankBill` or `Bond`, override the helper
`_build_cash_flows()`, not `set_cash_flows()`: the constructors and every setter call the helper.
Because the constructor calls it, set whatever your helper needs before `super().__init__(...)`.

```python
flows = CashFlows()
flows.add_cash_flow(0, -100)
flows.add_cash_flow(0.5, 2.25)
flows.add_cash_flow(1, 102.25)
print(flows.get_cash_flows())    # [(0, -100), (0.5, 2.25), (1, 102.25)]
```

## `BankBill` (written `class Bank_bill` in the module)

A bank bill: pay the price today, receive the face value at maturity. The yield is a simple
interest rate: `price = face_value / (1 + ytm * maturity)`.

Inherits from: `CashFlows`.

| Attribute | Meaning | Unit |
|---|---|---|
| `face_value` | amount repaid at maturity | currency |
| `maturity` | time to maturity | years |
| `days` | the number of days given, or `None` if the maturity was given in years | days |
| `ytm` | yield to maturity, simple interest | decimal per year |
| `price` | price paid today | currency |
| `maturities`, `amounts` | the two cash flows: `(0, -price)` and `(maturity, face_value)` | |

| Method | Returns | Errors |
|---|---|---|
| `BankBill(face_value=100, maturity=0.25, ytm=None, price=None, days=None)` | a bill. If `days` is given, `maturity = days / 365`. Give `ytm` or `price` and the other is calculated; give neither and the bill is at par (`ytm = 0.0`, `price = face_value`); give both and they are stored as given, unchecked | `ValueError` if `face_value <= 0` or the maturity is `<= 0`; `ValueError` if only a price is given and it is `<= 0` |
| `set_ytm(ytm)` | nothing; quotes the bill by yield and calculates the price | `ValueError` if `1 + ytm * maturity <= 0` |
| `set_price(price)` | nothing; quotes the bill by price and calculates the yield | `ValueError` if `price <= 0` |
| `set_face_value(face_value)` | nothing; then recalculates what was not quoted | `ValueError` if `face_value <= 0` |
| `set_maturity(maturity)` | nothing; sets `days` to `None`; then recalculates what was not quoted | `ValueError` if `maturity <= 0` |
| `set_days(days)` | nothing; sets `maturity = days / 365`; then recalculates what was not quoted | `ValueError` if `days <= 0` |
| `set_cash_flows()` | nothing; rebuilds the two cash flows. Rarely needed, because every setter already does it | |
| `get_price()`, `get_face_value()`, `get_maturity()`, `get_ytm()` | the attribute of the same name. Kept for older code | |
| `print(bill)` | `BankBill(face_value=100, maturity=0.2466, ytm=4.9400%, price=98.7966)` | |

Plus everything `CashFlows` has.

```python
bill = BankBill(face_value=100, days=90, ytm=0.0494)
print(bill)             # BankBill(face_value=100, maturity=0.2466, ytm=4.9400%, price=98.7966)
bill.set_price(98.80)
print(bill)             # BankBill(face_value=100, maturity=0.2466, ytm=4.9258%, price=98.8000)
```

## `Bond`

A coupon bond valued on a coupon date. The yield is compounded at the coupon frequency: the
price is the sum of each future cash flow divided by `(1 + ytm / frequency) ** k`, where `k` is
the number of coupon periods until it is paid.

Inherits from: `CashFlows`.

| Attribute | Meaning | Unit |
|---|---|---|
| `face_value` | amount repaid at maturity | currency |
| `maturity` | time to maturity; `maturity * frequency` must be a whole number | years |
| `coupon` | annual coupon **rate**, not a dollar amount | decimal per year |
| `frequency` | coupons per year | whole number |
| `ytm` | yield to maturity, compounded `frequency` times a year; `None` if unknown | decimal per year |
| `price` | price paid today; `None` if unknown | currency |
| `maturities`, `amounts` | `(0, -price)`, a coupon each period, and the last coupon with the face value at maturity | |

| Method | Returns | Errors |
|---|---|---|
| `Bond(face_value=100, maturity=3, coupon=0, frequency=4, ytm=None, price=None)` | a bond. Give `ytm` and the price is calculated; give `price` and the yield is solved for with `brentq` (if no yield between -90% and 1000% gives that price, the price is kept and `ytm` is `None`); give neither and the bond is at par (`price = face_value`, `ytm = coupon`); give both and they are stored as given, unchecked | `ValueError` if `coupon >= 1` or `coupon < 0`, if `face_value <= 0`, if `frequency` is not a positive whole number, or if `maturity * frequency` is not a whole number of periods |
| `coupon_payment()` | the coupon paid each period: `face_value * coupon / frequency` | |
| `set_ytm(ytm)` | nothing; quotes the bond by yield and calculates the price | `ValueError` if `maturity * frequency` is not whole |
| `set_price(price)` | nothing; quotes the bond by price and solves for the yield with `brentq`; the price is stored exactly as given | `ValueError` if `price <= 0`, or if no yield between -90% and 1000% gives that price |
| `set_face_value(face_value)` | nothing; then recalculates what was not quoted | `ValueError` if `face_value <= 0` |
| `set_maturity(maturity)`, `set_frequency(frequency)` | nothing; then recalculates what was not quoted. If `maturity * frequency` is no longer whole, the calculated quantity becomes `None` and the cash flows are emptied until a later setter makes the bond whole | `ValueError` from `set_frequency` if `frequency` is not a positive whole number |
| `set_coupon(coupon)` | nothing; then recalculates what was not quoted | `ValueError` if `coupon >= 1` or `coupon < 0` |
| `set_cash_flows()` | nothing; rebuilds the cash flows. Rarely needed, because every setter already does it | `ValueError` if the price is unknown or `maturity * frequency` is not whole |
| `get_price()`, `get_face_value()`, `get_maturity()`, `get_coupon_rate()`, `get_frequency()`, `get_ytm()` | the matching attribute (`get_coupon_rate()` returns `coupon`). Kept for older code | |
| `print(bond)` | `Bond(face_value=100, maturity=3, coupon=4.5000%, frequency=2, ytm=5.0000%, price=98.6230)` | |

Plus everything `CashFlows` has.

The default `frequency` is 4, kept because older code relies on it. Always pass `frequency`.

```python
bond = Bond(face_value=100, maturity=3, coupon=0.045, frequency=2, ytm=0.05)
print(bond.price)       # 98.6230 to four decimals
bond.set_price(98.50)
print(bond.ytm)         # 0.050451 to six decimals
```

## `Portfolio`

A collection of bank bills and bonds. It is a `CashFlows` (inheritance) and it has instruments
(composition).

Inherits from: `CashFlows`.

| Attribute | Meaning | Unit |
|---|---|---|
| `bank_bills` | the bank bills, in the order added | list |
| `bonds` | the bonds, in the order added | list |
| `maturities`, `amounts` | a copy of every cash flow of every instrument, bonds first and then bank bills. Cash flows on the same date are **not** netted, so time 0 appears once per instrument | |

| Method | Returns | Errors |
|---|---|---|
| `Portfolio()` | an empty portfolio | |
| `add_instrument(instrument)` | nothing; puts a bank bill or a bond in the right list and rebuilds the cash flows | `TypeError` if it is neither |
| `add_bank_bill(bank_bill)`, `add_bond(bond)` | nothing; append to one list and rebuild the cash flows | |
| `get_instruments()` | one list: bank bills, then bonds, each in the order added | |
| `get_bank_bills()`, `get_bonds()` | the two lists | |
| `total_value()` | the sum of the prices of every instrument | |
| `set_cash_flows()` | nothing; rebuilds the cash flow list. Call it if you change an instrument after adding it | |
| `print(portfolio)` | `Portfolio(2 bank bills, 2 bonds)` | |

Plus everything `CashFlows` has.

```python
portfolio = Portfolio()
portfolio.add_instrument(BankBill(face_value=100, days=90, ytm=0.0494))
portfolio.add_instrument(Bond(face_value=100, maturity=3, coupon=0.045, frequency=2, ytm=0.045))
print(len(portfolio.get_cash_flows()))    # 9: two from the bill and seven from the bond
```

## `ZeroCurve`

A zero curve: discount factors and zero rates at a set of maturities (nodes), with rules for
what happens between and beyond them.

Inherits from: nothing.

| Attribute | Meaning | Unit |
|---|---|---|
| `maturities` | the nodes, sorted, always starting with 0 (today) | years (list) |
| `zero_rates` | the zero rate at each node; the entry for time 0 repeats the first node's rate | decimal per year, continuously compounded (list) |
| `discount_factors` | the value today of 1 paid at each node; 1.0 at time 0 | number (list) |
| `AtMats` | the accumulation factor at each node, `1 / discount factor`. "AtMat" (amount at maturity) is the older name | number (list) |

You do not need to touch these lists: the methods keep them consistent.

| Method | Returns | Errors |
|---|---|---|
| `ZeroCurve()` | a curve holding only today's node | |
| `add_zero_rate(maturity, zero_rate)` | nothing; adds a node from a continuously compounded zero rate. Any order; a maturity already there is replaced; a maturity of 0 is ignored | `ValueError` if `maturity < 0` |
| `add_discount_factor(maturity, discount_factor)` | nothing; adds a node from a discount factor | `ValueError` if `discount_factor <= 0`, if `maturity < 0`, or if `maturity == 0` with a factor other than 1 |
| `get_discount_factor(maturity)` | a float: 1.0 at time 0, the node's value at a node, interpolated between nodes | `ValueError` if `maturity < 0` or beyond the last node |
| `get_zero_rate(maturity)` | the continuously compounded zero rate; at time 0, the first node's rate | `ValueError` on a curve with no nodes, or outside the curve |
| `get_accumulation_factor(maturity)` | `1 / discount factor`. Preferred name | as `get_discount_factor` |
| `get_AtMat(maturity)` | the same number. Older name | as `get_discount_factor` |
| `get_forward_rate(start, end)` | the continuously compounded forward rate, `log(DF(start) / DF(end)) / (end - start)` | `ValueError` if `end <= start` or either date is outside the curve |
| `get_nodes()` | a list of `(maturity, zero_rate, discount_factor)` tuples, without today's node | |
| `get_zero_curve()` | two lists, `(maturities, discount_factors)`, **with** today's node. Kept for older code | |
| `npv(cash_flows)` | the sum of `amount * DF(maturity)` over every cash flow, time 0 included. For an instrument: value minus price | `ValueError` if a cash flow is beyond the last node; `TypeError` if the object has no cash flows to read |
| `pv(cash_flows)` | the same sum over cash flows after today only. For an instrument: the value of what the buyer receives | as `npv` |
| `shifted(shift)` | a new `ZeroCurve` with every zero rate moved by `shift` (a parallel shift). The original is not changed | |
| `print(curve)` | `ZeroCurve(5 nodes, last at 5 years)` | |

For an instrument, `npv(instrument) == pv(instrument) - instrument.price`.

```python
curve = ZeroCurve()
curve.add_zero_rate(1, 0.042)
curve.add_zero_rate(2, 0.045)
print(curve.get_discount_factor(1.5))    # 0.936131 to six decimals
```

## `YieldCurve`

A `ZeroCurve` that can build itself from the prices of bank bills and bonds (a bootstrap). In
the market "yield curve" usually means bond yields against maturity; this class holds zero
rates bootstrapped from such yields. The name is kept because other course code uses it.

Inherits from: `ZeroCurve`.

| Attribute | Meaning | Unit |
|---|---|---|
| `portfolio` | the `Portfolio` the curve is built from, or `None` | |

Plus the four lists of a `ZeroCurve`.

| Method | Returns | Errors |
|---|---|---|
| `YieldCurve()` | an empty curve with no portfolio | |
| `set_constituent_portfolio(portfolio)` | nothing; stores the portfolio that `bootstrap()` will use | |
| `bootstrap()` | nothing; empties the curve, then adds one node per instrument, shortest maturity first. A bill gives `price / face_value`. A bond gives `(price - PV of earlier flows) / final flow` | `ValueError` if no portfolio is set, if an instrument has a maturity `<= 0`, if two instruments share a maturity, or if a bond has a cash flow beyond the last node built so far |

Plus everything `ZeroCurve` has.

Each bond may reach only one new maturity: all its earlier coupon dates must already be covered by the curve (a date between two nodes is interpolated).
The order in which instruments were added to the portfolio does not matter.

```python
portfolio = Portfolio()
portfolio.add_instrument(BankBill(face_value=100, maturity=0.5, ytm=0.042))
portfolio.add_instrument(Bond(face_value=100, maturity=1, coupon=0.04, frequency=2, ytm=0.044))
curve = YieldCurve()
curve.set_constituent_portfolio(portfolio)
curve.bootstrap()
print(curve.npv(portfolio))    # 0.0 to rounding error: the curve reprices its inputs
```

---

## Module functions

### In `curve_classes_and_functions.py`

| Function | Returns | Errors |
|---|---|---|
| `exp_interp(xs, ys, x)` | the `y` value at `x`, interpolated log-linearly between the two neighbouring points: `y0 * (y1 / y0) ** ((x - x0) / (x1 - x0))`. It interpolates **factors** (discount or accumulation factors), not rates. A float; if `x` is a list, tuple, NumPy array or pandas Series, a NumPy array | `ValueError` if there are fewer than two points, the lengths differ, `xs` is not strictly increasing, any `y <= 0`, or `x` is outside `xs[0]` to `xs[-1]` |
| `dv01(curve, cash_flows)` | `(curve.shifted(-0.0001).pv(cash_flows) - curve.shifted(0.0001).pv(cash_flows)) / 2`: the fall in PV, in currency, for a one basis point parallel rise in zero rates | as `ZeroCurve.pv` |
| `curve_duration(curve, cash_flows)` | `dv01 / 0.0001 / pv`, in years. For a single future payment it equals its maturity | `ValueError` if the PV is 0 |
| `zero_curve_from_csv(path)` | a `ZeroCurve` read from a CSV file with columns `maturity_years` and `zero_rate` (other columns are ignored) | `ValueError` if either column is missing |

### In `rate_tools.py`

Rates are decimals per year. `frequency` is compounding periods per year, a positive whole
number.

| Function | Returns | Errors |
|---|---|---|
| `bill_price(face_value, ytm, days)` | `face_value / (1 + ytm * days / 365)` | `ValueError` if `days <= 0` or `face_value <= 0` |
| `bill_yield(face_value, price, days)` | `(face_value / price - 1) * 365 / days`: the simple yield, actual/365 | `ValueError` if `days <= 0` or `price <= 0` |
| `effective_annual_rate(rate, frequency)` | `(1 + rate / frequency) ** frequency - 1` | `ValueError` if `frequency` is not a positive whole number |
| `to_continuous(rate, frequency)` | `frequency * log(1 + rate / frequency)`: the equivalent continuous rate | `ValueError` for a bad `frequency`, or if `1 + rate / frequency <= 0` |
| `from_continuous(rate, frequency)` | `frequency * (exp(rate / frequency) - 1)`: the inverse of `to_continuous` | `ValueError` for a bad `frequency` |
| `convert_frequency(rate, from_frequency, to_frequency)` | the rate converted from one compounding frequency to another | as the two above |
| `simple_to_continuous(rate, years)` | `log(1 + rate * years) / years`: a simple rate over a term to the continuous zero rate for that term | `ValueError` if `years <= 0` |
| `discount_factor(zero_rate, years)` | `exp(-zero_rate * years)` | |
| `accumulation_factor(zero_rate, years)` | `exp(zero_rate * years)` | |
| `forward_rate(discount_factor_start, discount_factor_end, start, end)` | `log(discount_factor_start / discount_factor_end) / (end - start)` | `ValueError` if `end <= start`, or if a discount factor is not positive |

---

## Old and new names

Some names in this repository were written before the course adopted PEP 8, Python's style
guide. The labs and older code use them, so they stay. In each pair below the first name is the
original and is where the code is defined; the second is the preferred name for new code and is
a second name for exactly the same thing.

| Original name (the definition) | Preferred name for new code | Notes |
|---|---|---|
| `Bank_bill` | `BankBill` | One class with two names: `BankBill is Bank_bill` is `True`. A class keeps the name in its `class` statement, so `type(bill).__name__` and error messages say `Bank_bill`; `print(bill)` says `BankBill(...)` |
| `ZeroCurve.get_AtMat(maturity)` | `ZeroCurve.get_accumulation_factor(maturity)` | The same calculation |
| `ZeroCurve.AtMats` (attribute) | none: the list keeps its name | The accumulation factor at each node. Use `get_accumulation_factor` rather than reading the list |

The instruments also have `get_...()` methods that only return an attribute. They are kept for
older code. In new code read the attribute.

| Older method | Attribute to read instead |
|---|---|
| `get_price()` | `price` |
| `get_face_value()` | `face_value` |
| `get_maturity()` | `maturity` |
| `get_ytm()` | `ytm` |
| `Bond.get_coupon_rate()` | `coupon` |
| `Bond.get_frequency()` | `frequency` |

The curve's `get_...(maturity)` methods are different: they calculate something, so they are
the right way to read a curve.

---

## Conventions

**Units**

- Time is in years from today, as a number (`maturity`, `start`, `end`). Where an argument is
  called `days` it is a number of days, converted with `days / 365`.
- Rates and yields are decimals per year: `0.05` is 5%.
- Money is in currency units. All the examples use a face value of 100 unless they say otherwise.

**Signs**

- Cash flows are seen from the buyer's side. The price paid today is a negative amount at
  time 0; coupons and face value received later are positive.

**Compounding bases**

| Rate | Basis |
|---|---|
| Bank bill yield (`BankBill.ytm`) | simple interest on actual/365 |
| Bond yield (`Bond.ytm`) | compounded at the coupon frequency |
| Zero rate and forward rate on a curve | continuously compounded |

**The three curve rules**

1. Today: the discount factor at time 0 is exactly 1. A zero rate at time 0 itself is not
   defined, so `get_zero_rate(0)` returns the first node's rate.
2. Between nodes: discount factors are interpolated log-linearly, which holds the forward rate
   constant between two neighbouring nodes. Between today and the first node the zero rate is
   flat at the first node's rate.
3. Beyond the last node: the curve has no information, so it raises a `ValueError`. It never
   extrapolates.

**What an instrument keeps fixed**

A bill or bond remembers whether you quoted a yield or a price, and keeps that fixed when you
change anything else (the face value, maturity, days, coupon or frequency).

| What was quoted | How the instrument gets there | What changing anything else then does |
|---|---|---|
| nothing (at par) | created with neither `ytm` nor `price` | it stays at par: `price = face_value`; `ytm` is the coupon rate for a bond and `0.0` for a bill |
| a yield | created with `ytm` only, or `set_ytm(ytm)` | keeps the yield, recalculates the price |
| a price | created with `price` only, or `set_price(price)` | keeps the price, recalculates the yield |
| both, as given | created with both `ytm` and `price`; or `ytm` or `price` was changed without `set_ytm` or `set_price`, for example by `bond.price = 95` or by a child class | changes neither: both stay exactly as they are |

After any change the cash flow list is rebuilt from the current price.

---

## Simplifications in the code and the curve

A real bond pricer and a real curve builder handle each of these. None changes the ideas.

1. Bank bills and government bonds are mixed in one curve, although they are different
   borrowers.
2. In the bootstrap, bill maturities of 0.25 and 0.5 years stand for nominal 90 and 180-day
   bills.
3. The Reserve Bank's interpolated 2, 3 and 5-year yields are treated as par bonds with exactly
   those maturities, and the other half-year points are our own straight-line interpolation.
4. A bond is valued on a coupon date: no accrued interest, no clean and dirty prices, no
   ex-interest period.
5. No settlement delay and no business-day adjustment of payment dates.
6. Discount factors are interpolated log-linearly, so forward rates jump at each node.
7. No extrapolation beyond the last node (5 years for the Reserve Bank curve).
