# FM_yield_curve: classes, bonds and a zero curve (week 3)

Week 3 of the Financial Modelling course has two aims. The method is **object-oriented
programming**: you learn to write classes, starting from nothing. The product is a **zero
curve** that you bootstrap from Reserve Bank of Australia yields and then use to value bank
bills and bonds and to measure interest-rate risk. Along the way you learn the interest-rate
arithmetic the curve needs, find a bond's yield from its price with `scipy.optimize.brentq`,
and turn the week's `assert` checks into `pytest` tests.

## Where this fits

Week 3 of 6. Before: FM_equity_research. After: FM_momentum. The curve you build here is used
again in week 6 (FM_options) to discount option payoffs.

## Before you start

You need weeks 1 and 2 (FM_intro and FM_equity_research): Python functions, lists and
dictionaries, writing and importing a module, pandas and Matplotlib basics, and the bond
pricing function from week 1 notebook 6. From week 2 this week uses `assert`, `raise` and the
one class you copied there as a recipe (`ReportPDF`). No knowledge of classes is assumed: they
are taught from zero in notebook 3.

## Getting started in a Codespace

1. **Open this repository in a Codespace.** On the repository page click the green **Code**
   button, choose the **Codespaces** tab, then **Create codespace on main**. It takes a minute
   or two to start, and it installs the libraries in `requirements.txt` for you.
2. **Open the first notebook**, `1_rates_and_compounding.ipynb`. When VS Code asks for a
   kernel, choose **Python 3**.
3. **If an import fails** with `ModuleNotFoundError`, open a terminal
   (menu **Terminal > New Terminal**), run the line below, then restart the kernel.

   ```bash
   pip install -r requirements.txt
   ```

## Contents

Work through the notebooks in number order. Each one ends with a **Your turn** section of five
exercises with collapsed solutions.

| Notebook | What you learn | Core | With optional |
|---|---|---|---|
| [1_rates_and_compounding.ipynb](1_rates_and_compounding.ipynb) | Simple interest and bank bills priced by days, compounding frequency, the effective annual rate, continuous compounding, converting between bases, discount and accumulation factors | 60 min | 75 min |
| [2_zero_rates_forwards_and_interpolation.ipynb](2_zero_rates_forwards_and_interpolation.ipynb) | Zero rates, forward rates, interpolating a discount factor between two known points, first plots of a curve | 60 min | 75 min |
| [3_classes_and_objects.ipynb](3_classes_and_objects.ipynb) | Classes from zero: `class`, `__init__`, `self`, attributes, methods, `__repr__`, rejecting bad input; builds the `CashFlows` class | 75 min | 90 min |
| [4_inheritance_bills_and_bonds.ipynb](4_inheritance_bills_and_bonds.ipynb) | Inheritance and overriding, a bank bill class, a bond class, yield from price with `brentq`, polymorphism, a `Portfolio` | 90 min | 110 min |
| [5_the_zero_curve_class.ipynb](5_the_zero_curve_class.ipynb) | The `ZeroCurve` class: nodes and rules, plotting, the PV and NPV of cash flows, instruments and portfolios | 75 min | 90 min |
| [6_bootstrapping_a_zero_curve.ipynb](6_bootstrapping_a_zero_curve.ipynb) | Bootstrapping by hand, the `YieldCurve` class, a curve from Reserve Bank of Australia data, par, zero and forward rates, the simplifications made | 75 min | 100 min |
| [7_duration_dv01_and_testing.ipynb](7_duration_dv01_and_testing.ipynb) | Bumping the curve, DV01 and duration, Silicon Valley Bank, from `assert` to `pytest`, using AI well | 60 min | 90 min |
| **Total** | | **about 8 hours 15 minutes** | **about 10 hours 30 minutes** |

The times are estimates. "Optional" material is there if you want more practice or more depth,
and nothing later depends on it. It is always labelled: an optional section has "(optional)"
at the end of its heading, an optional part of a section sits under a heading that starts
"Optional:", and in every notebook exercises 4 and 5 are optional.

[class_reference.md](class_reference.md) is a reference page, not a lesson: a diagram of the
six classes, a table of what each class and function does, and the old and new names. Use it
when you need to look something up.

![Class diagram](images/class_diagram.png)

## Data

The notebooks read three small files in [data/](data/):

- `rba_yields_2026-12-16.csv`: seven yields published by the Reserve Bank of Australia for
  16 December 2026 (three bank bill rates and four government bond yields).
- `bootstrap_inputs_2026-12-16.csv`: the two bills and nine bonds that notebook 6 bootstraps,
  derived from the first file.
- `zero_curve_2026-12-16.csv`: the zero curve that comes out of the bootstrap. Notebook 7 loads
  it, and week 6 uses a copy of it.

[data/README.md](data/README.md) gives the source, date, columns and caveats of each file.
Every notebook runs from these files without a network connection. Notebook 6 also shows how
to download the latest yields; that cell is switched off by default.

## The modules, tests and tools

Three modules hold the finished code. You write most of it yourself in the notebooks first,
then import it from the module.

| Module | Contents | Written in |
|---|---|---|
| [rate_tools.py](rate_tools.py) | Functions for bill prices, compounding conversions, discount factors and forward rates | notebooks 1 and 2 |
| [instrument_classes.py](instrument_classes.py) | `CashFlows`, `BankBill`, `Bond`, `Portfolio` | notebooks 3 and 4 |
| [curve_classes_and_functions.py](curve_classes_and_functions.py) | `exp_interp`, `ZeroCurve`, `YieldCurve`, `dv01`, `curve_duration`, `zero_curve_from_csv` | notebooks 2, 5, 6 and 7 |

**Tests.** The [tests/](tests/) folder holds `pytest` tests for the three modules and the data
files. Notebook 7 explains them. Run them from the repository folder with:

```bash
python3 -m pytest
```

**Tools.** The [tools/](tools/) folder is for the people who maintain the course: one script
rebuilds the data files and one redraws the class diagram. You do not need to run either.

**Labs.** The labs for this week are in the separate `FM_labs` repository, not here.

### Conventions used in the code

- Time is measured in years from today, so a maturity of 0.25 is three months. A bank bill can
  be given a number of days instead, which is converted with `days / 365`.
- Rates and yields are decimals per year: `0.05` is 5%.
- Cash flows are seen from the buyer's side: the price paid is a negative amount at time 0.
- Three compounding bases are used, and each rate has exactly one:
  a bank bill yield is a simple interest rate, `price = face_value / (1 + ytm * days / 365)`;
  a bond yield is compounded at the bond's coupon frequency;
  a zero rate on a curve is continuously compounded.
- `coupon` is the annual coupon **rate** as a decimal, not a dollar amount. (Week 1's
  `bond_valuation` took the coupon in dollars.)
- An instrument remembers whether you quoted a yield or a price, and keeps that fixed when you
  change anything else.
- A curve always has a discount factor of 1 at time 0. Between two nodes the forward rate is
  held constant. Below the first node the zero rate is flat at that node's rate. Beyond the
  last node the curve raises a `ValueError`: it never extrapolates.

### Simplifications we are making

A real bond pricer and a real curve builder handle each of these. None changes the ideas in
this week.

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

Time is a float in years, bills can be given in days and bonds cannot, and yields are entered
by hand.

## Using these classes from another repository

Another repository can install the three modules with pip:

```bash
pip install "fm-yield-curve @ git+https://github.com/howesrichard/FM_yield_curve@v1.0.0"
```

The tag `v1.0.0` is created when this version is released. After installing, the modules import
as they do here:

```python
from curve_classes_and_functions import ZeroCurve

curve = ZeroCurve()
curve.add_zero_rate(1, 0.042)
curve.add_zero_rate(2, 0.045)
print(curve.get_discount_factor(1.5))
```

The package holds the three modules only. It does not include the files in `data/`.

## Using AI assistants

**Using AI assistants.** In week 1 you were asked not to use AI coding assistants. From week 2
onward you may use them, for example GitHub Copilot or a chat assistant, on two conditions. You must
understand your code and be able to explain any line of it when asked. And anything you submit must
say how you used AI: which tool, for what, and how you checked the result. Never paste API keys,
passwords or other people's personal information into an assistant. Notebook 7 has a short section,
"Using AI well", on how to specify a task, check the answer against a value you already know, and
what to do when the answer is wrong.

## Getting help

- **You edited a module and the notebook still runs the old code**: restart the kernel, then
  run the notebook from the top. An `import` only reads a module once per kernel.
- **`ModuleNotFoundError`**: run `pip install -r requirements.txt` in the terminal, then
  restart the kernel. If the missing module is `rate_tools`, `instrument_classes` or
  `curve_classes_and_functions`, check that the notebook is in the same folder as those files.
- **`ValueError` from a curve** ("maturity ... is outside the curve"): you asked for a maturity
  beyond the last node, usually because a bond has a cash flow later than the curve ends.
- **`ValueError: coupon is a rate written as a decimal`**: `Bond` takes `coupon=0.05`, not
  `coupon=5` or a dollar amount.
- **An error you do not understand**: read the last line of the traceback first (week 1,
  notebook 1).
- Otherwise ask in the course forum or at the next session.

## Glossary additions

Terms new this week. "Library", "module" and "package" keep their week 1 meanings: the three
`.py` files here are modules, and the thing another repository installs with pip is a package.

| Term | Meaning in this course |
|---|---|
| **class** | A definition of a kind of object: what data it holds and what it can do. |
| **object** (instance) | One thing made from a class. `bill = BankBill(...)` makes an object. |
| **attribute** | A piece of data stored on an object, read with a dot: `bill.price`. |
| **method** | A function that belongs to an object, called with a dot: `bill.set_ytm(0.05)`. |
| **inheritance** | Writing a class as a special kind of another class. `BankBill(CashFlows)` gets everything `CashFlows` has. The original is the parent, the new one the child. |
| **override** | A child class defining a method its parent already has, so the child's version is used. |
| **polymorphism** | Different kinds of object answering the same method call in their own way. |
| **composition** | An object that holds other objects, as a `Portfolio` holds bills and bonds. |
| **bank bill** | A short-term instrument with one payment: you pay the price today and receive the face value at maturity. In Australia its yield is a simple interest rate on an actual/365 basis. |
| **coupon rate / coupon payment** | The annual rate as a decimal; the dollar amount paid each period (`face_value * coupon / frequency`). |
| **yield to maturity** | The single rate that makes the value of an instrument's payments equal its price. Always quoted with a basis. |
| **compounding basis** | How a quoted rate turns into interest: simple, compounded `m` times a year, or continuous. A rate without its basis is incomplete. |
| **effective annual rate (EAR)** | The annually compounded rate that earns the same over one year. |
| **discount factor** `DF(t)` | The value today of 1 paid at time `t`. |
| **accumulation factor** | The value at time `t` of 1 invested today; `1 / DF(t)`. Older code in this repository calls it **AtMat**. |
| **zero rate** | The continuously compounded rate `z(t)` with `DF(t) = exp(-z(t) * t)`: the yield on a single payment at `t`. |
| **zero curve** | Zero rates (equivalently discount factors) for a range of maturities. The points we know are its **nodes**. |
| **forward rate** | The rate between two future dates implied by today's curve. Not a forecast. |
| **par yield** | The coupon rate at which a bond of a given maturity is priced at its face value. |
| **yield curve** | In the market, usually yields of bonds against maturity. The class `YieldCurve` in this repository holds a zero curve bootstrapped from such yields. |
| **term structure** | How interest rates differ by maturity. |
| **bootstrapping** | Building a zero curve one maturity at a time from instrument prices, shortest first. |
| **interpolation** | Estimating a value between two nodes. This week: log-linear in the discount factor, which holds the forward rate constant between nodes. |
| **PV / NPV** | Present value of the cash flows received; that value minus the price paid. |
| **basis point** | One hundredth of one per cent: 0.0001. |
| **DV01** | The dollar fall in value for a one basis point rise in rates. |
| **duration** | The percentage fall in value for a one percentage point rise in rates, in years. |
| **root finding** | Finding the input at which a function equals zero, here with `scipy.optimize.brentq`. |
| **test** | A function containing `assert` statements that `pytest` runs to check code against known answers. |

## Licence

MIT. See [LICENSE](LICENSE).
