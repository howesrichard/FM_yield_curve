# FM_yield_curve: classes, bonds and a zero curve (Day 3)

Day 3 of the Financial Modelling course, a six-day taught course for people who work or want to
work in finance and are new to Python. The day has two aims. The method is **object-oriented
programming**: you learn to write classes, starting from nothing. The product is a **zero
curve** that you bootstrap from Reserve Bank of Australia yields and then use to value bank
bills and bonds and to measure interest-rate risk. The day ends with an AI session in which you
write a test before you ask an assistant for the code.

## The six days

| Day | Repository | Subject |
|---|---|---|
| 1 | [FM_intro](https://github.com/howesrichard/FM_intro) | Python, pandas and Git: the tools for the rest of the course |
| 2 | [FM_equity_research](https://github.com/howesrichard/FM_equity_research) | Data and valuation: prices, financial statements, a discounted cash flow model, Excel and a PDF report |
| **3 (today)** | **[FM_yield_curve](https://github.com/howesrichard/FM_yield_curve)** | **Classes, bank bills and bonds, and a zero curve bootstrapped from market yields** |
| 4 | [FM_momentum](https://github.com/howesrichard/FM_momentum) | Backtesting done properly, with momentum as the case study |
| 5 | [FM_portfolio_optimisation](https://github.com/howesrichard/FM_portfolio_optimisation) | Building portfolios from data, and what goes wrong |
| 6 | [FM_options](https://github.com/howesrichard/FM_options) | Pricing options three ways, and an introduction to machine learning |

## Before the day

- **Pre-work**: the [FM_intro app](https://howesrichard.github.io/FM_intro/python_basics_app/), completed before
  Day 1: functions, loops, lists and dictionaries, the terminal and Git.
- **Day 1 (FM_intro)**: writing and importing a module, pandas and Matplotlib basics, and a function that
  prices a bond.
- **Day 2 (FM_equity_research)**: `assert`, `raise`, and how to specify a task for an AI assistant
  and check the answer.
- No knowledge of classes is assumed. They are taught from zero in notebook 2.

There is nothing to prepare for Day 3 itself.

## What you will be able to do by the end of the day

1. Say what basis a quoted rate is on, and move between a yield, a discount factor, a zero rate
   and a forward rate.
2. Write a small class (`__init__`, `self`, a method, `__repr__`, a `raise`) and a child class that
   inherits from it, and read the course's `CashFlows`, `BankBill` and `Bond` classes.
3. Find a yield from a price numerically with `scipy.optimize.brentq`, and confirm it by repricing.
4. Bootstrap a zero curve from bills and bonds with `YieldCurve`, and check that it reprices every
   input.
5. Measure interest-rate risk by bumping the curve (DV01, duration), and write a `pytest` test
   before the code it tests.

## Run sheet

Times are a guide, and the instructor may move them.

| Time | Min | Activity | Notebook and section |
|---|---|---|---|
| 09:00 | 15 | Opening: quiz on Day 2, today's outcomes | |
| 09:15 | 20 | Rates, the bank bill, discount factors | Notebook 1, sections 1 to 5 |
| 09:35 | 5 | **Hands-on**: the yield of a bill | Notebook 1, exercise 1 |
| 09:40 | 19 | Zero rates, forward rates, interpolation (ends with 2 minutes **hands-on**) | Notebook 1, sections 6 to 8 |
| 09:59 | 27 | Your first class | Notebook 2, sections 1 to 4 |
| 10:26 | 4 | Time in hand | |
| 10:30 | 15 | *Break* | |
| 10:45 | 9 | `__repr__`, and rejecting bad input | Notebook 2, sections 5 and 6 |
| 10:54 | 21 | **Hands-on**: the `Holding` class | Notebook 2, exercises 1 to 3 |
| 11:15 | 11 | The `CashFlows` class and the module | Notebook 2, sections 7 and 8 |
| 11:26 | 25 | Inheritance; a bank bill (2 minutes **hands-on**) and a bond | Notebook 3, sections 1 to 3 |
| 11:51 | 13 | Yield from price with `brentq` (5 minutes **hands-on**) | Notebook 3, section 4 |
| 12:04 | 5 | Polymorphism; a portfolio | Notebook 3, sections 5 and 6 |
| 12:09 | 11 | `ZeroCurve` and its six rules | Notebook 4, section 1 |
| 12:20 | 10 | Time in hand | |
| 12:30 | 60 | *Lunch* | |
| 13:30 | 35 | **Lab**: a corporate bond class | Day 3 Lab 1 |
| 14:05 | 13 | PV and NPV | Notebook 4, sections 2 and 3 |
| 14:18 | 4 | **Hands-on**: value three payments | Notebook 4, exercise 1 |
| 14:22 | 20 | Bootstrapping by hand, `YieldCurve`, checking the curve | Notebook 5, sections 1 to 5 |
| 14:42 | 5 | **Hands-on**: bootstrap a curve yourself | Notebook 5, end of section 5 |
| 14:47 | 7 | A curve from Reserve Bank data | Notebook 5, section 6 |
| 14:54 | 6 | Time in hand | |
| 15:00 | 15 | *Break* | |
| 15:15 | 22 | DV01 (3 minutes **hands-on**), duration, Silicon Valley Bank | Notebook 6, sections 1 to 4 |
| 15:37 | 60 | **AI session 2**: tests first, and context. You write a test before any code exists | [ai_session/](ai_session/AI_2_tests_first_and_context.ipynb) |
| 16:37 | 8 | Time in hand | |
| 16:45 | 15 | Wrap-up and exit ticket | |

## Contents

Every notebook has a **Part A, in class**, and a **Part B, going further**, for after class.
Part A runs on its own, and nothing later in the day depends on a Part B. Exercises have
collapsed solutions. The after-class times are estimates.

| Notebook | In class (Part A) | Min | Going further (Part B) | Min |
|---|---|---|---|---|
| [1_rates_discount_factors_and_forwards.ipynb](1_rates_discount_factors_and_forwards.ipynb) | Simple interest and bank bills by days, continuous compounding, discount factors, zero and forward rates, interpolation | 44 | Converting between compounding bases, back-to-back periods, plots of the curve and of the factors, saving the functions | 85 |
| [2_classes_and_objects.ipynb](2_classes_and_objects.ipynb) | Classes from zero: `class`, `__init__`, `self`, methods, `__repr__`, rejecting bad input; the `CashFlows` class | 68 | Attributes or methods, `enumerate`, matching floats | 35 |
| [3_inheritance_bills_and_bonds.ipynb](3_inheritance_bills_and_bonds.ipynb) | Inheritance and overriding, a bank bill, a bond, yield from price with `brentq`, polymorphism, a `Portfolio` | 43 | Three checks of the bond price, `set_price` inside the class, the module's version, simplifications, a check of `brentq`, polymorphism at work | 60 |
| [4_the_zero_curve_class.ipynb](4_the_zero_curve_class.ipynb) | `ZeroCurve` and its six rules, the PV and NPV of cash flows and instruments | 28 | Building a curve class, forward rates, plots, portfolios | 60 |
| [5_bootstrapping_a_zero_curve.ipynb](5_bootstrapping_a_zero_curve.ipynb) | Bootstrapping by hand, `YieldCurve`, checking a curve, a curve from Reserve Bank of Australia data | 32 | A second bond by hand, limits of the method, reading the curve, par, zero and forward rates, the general bootstrap | 60 |
| [6_duration_and_dv01.ipynb](6_duration_and_dv01.ipynb) | Bumping the curve, DV01, duration, Silicon Valley Bank | 22 | How good the duration rule of thumb is, a picture of the shift, the DV01 of a portfolio, an invented bank | 55 |
| [ai_session/AI_2_tests_first_and_context.ipynb](ai_session/AI_2_tests_first_and_context.ipynb) | `pytest`, tests before code, context, a repository instruction file, a first look at an agent | 60 | Writing the function by hand, testing that an error is raised | 20 |

[class_reference.md](class_reference.md) is a reference page, not a lesson: a diagram of the
six classes, a table of what each class and function does, and the old and new names. Use it
when you need to look something up.

![Class diagram](images/class_diagram.png)

## The lab

**Day 3 Lab 1: a corporate bond class** (13:30, 35 minutes, in pairs). You write a child class of
`Bond` for a bond whose yield is a reference bond's yield plus a credit spread. The labs are not in
this repository. The instructor distributes the lab on the day; save it in this repository's top
folder, beside the modules, so that its imports work. Git ignores it there, so your answers are not
committed by accident.

## The AI session

**AI session 2: tests first, and context** (15:37, 60 minutes), in
[ai_session/](ai_session/AI_2_tests_first_and_context.ipynb). You learn `pytest`, write a test for a
function that does not exist yet, ask GitHub Copilot for it with and without the context it needs,
and write an instruction file that tells an assistant this repository's conventions. The
instructor then shows an agent doing the same task. The folder also holds an example instruction
file, three sample answers and a finished test file, so the session can be done without Copilot.

## Using AI assistants

**Using AI assistants.** On Day 1 you were asked not to use AI coding assistants. From Day 2
onward you may use them, for example GitHub Copilot or a chat assistant, on two conditions. You must
understand your code and be able to explain any line of it when asked. And anything you submit must
say how you used AI: which tool, for what, and how you checked the result. Never paste API keys,
passwords or other people's personal information into an assistant.

Today's AI session, at 15:37, is about writing the test before you ask and giving the assistant the
context it needs.

## Getting started in a Codespace

1. **Open this repository in a Codespace.** On the repository page click the green **Code**
   button, choose the **Codespaces** tab, then **Create codespace on main**. It takes a minute
   or two to start, and it installs the libraries in `requirements.txt` for you.
2. **Open the first notebook**, `1_rates_discount_factors_and_forwards.ipynb`. When VS Code asks for a kernel,
   choose **Python 3**.
3. **If an import fails** with `ModuleNotFoundError`, open a terminal
   (menu **Terminal > New Terminal**), run the line below, then restart the kernel.

   ```bash
   pip install -r requirements.txt
   ```

## Data

The notebooks read three small files in [data/](data/):

- `rba_yields_2026-12-16.csv`: seven yields published by the Reserve Bank of Australia for
  16 December 2026 (three bank bill rates and four government bond yields).
- `bootstrap_inputs_2026-12-16.csv`: the two bills and nine bonds that notebook 5 bootstraps,
  derived from the first file.
- `zero_curve_2026-12-16.csv`: the zero curve that comes out of the bootstrap. Notebook 6 loads
  it, and FM_options (Day 6) holds a copy of it.

[data/README.md](data/README.md) gives the source, date, columns and caveats of each file.
Every notebook runs from these files without a network connection. Notebook 5, section G3,
also shows how to download the latest yields; that cell is switched off by default.

## The modules, tests and tools

Three modules hold the finished code. The notebooks build most of it
step by step, then import it from the module.

| Module | Contents | Taught in |
|---|---|---|
| [rate_tools.py](rate_tools.py) | Functions for bill prices, compounding conversions, discount factors and forward rates | notebook 1 |
| [instrument_classes.py](instrument_classes.py) | `CashFlows`, `BankBill`, `Bond`, `Portfolio` | notebooks 2 and 3 |
| [curve_classes_and_functions.py](curve_classes_and_functions.py) | `exp_interp`, `ZeroCurve`, `YieldCurve`, `dv01`, `curve_duration`, `zero_curve_from_csv` | notebooks 1, 4, 5 and 6 |

**Tests.** The [tests/](tests/) folder holds `pytest` tests for the three modules and the data
files. The AI session explains them. Run them from the repository folder with:

```bash
python3 -m pytest
```

**Tools.** The [tools/](tools/) folder is for the people who maintain the course. Two scripts
rebuild the data files and redraw the class diagram, and two check the notebooks: that Part A runs
without Part B, and that every pointer to a section or an exercise resolves. You do not need to run
any of them.

### Conventions used in the code

- Time is measured in years from today, so a maturity of 0.25 is three months. A bank bill can
  be given a number of days instead, which is converted with `days / 365`.
- Rates and yields are decimals per year: `0.05` is 5%.
- Cash flows are seen from the buyer's side: the price paid is a negative amount at time 0.
- Three compounding bases are used, and each rate has exactly one:
  a bank bill yield is a simple interest rate, `price = face_value / (1 + ytm * days / 365)`;
  a bond yield is compounded at the bond's coupon frequency;
  a zero rate on a curve is continuously compounded.
- `coupon` is the annual coupon **rate** as a decimal, not a dollar amount. (Day 1's
  `bond_valuation` took the coupon in dollars.)
- An instrument remembers whether you quoted a yield or a price, and keeps that fixed when you
  change anything else.
- A curve always has a discount factor of 1 at time 0. Between two nodes the forward rate is
  held constant. Below the first node the zero rate is flat at that node's rate. Beyond the
  last node the curve raises a `ValueError`: it never extrapolates.

### Simplifications we are making

A real bond pricer and a real curve builder handle each of these. None changes the ideas of
the day.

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
- **An error you do not understand**: read the last line of the traceback first (Day 1).
- Otherwise ask the instructor, or the person next to you.

## Glossary additions

Terms new today. They add to the glossaries of the earlier days. The basics (ticker, library, module,
notebook, Codespace) are in the FM_intro README. "Library", "module" and "package" keep their Day 1 meanings: the three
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
| **interpolation** | Estimating a value between two nodes. Today: log-linear in the discount factor, which holds the forward rate constant between nodes. |
| **PV / NPV** | Present value of the cash flows received; that value minus the price paid. |
| **basis point** | One hundredth of one per cent, 0.0001: 10 basis points is 0.10%. |
| **DV01** | The dollar fall in value for a one basis point rise in rates. |
| **duration** | The percentage fall in value for a one percentage point rise in rates, in years. |
| **root finding** | Finding the input at which a function equals zero, here with `scipy.optimize.brentq`. |
| **test** | A function containing `assert` statements that `pytest` runs to check code against known answers. |
| **context** (of an assistant) | What the assistant has been given to work from: your words, attached files, an instruction file. |
| **repository instruction file** | A text file of a repository's conventions that an AI assistant is given with every question. |
| **agent** | A language model with tools (reading and editing files, running commands), working in a loop until it judges the task done. |

## Renamed in the six-day refit

In December 2026 the repository was refitted from self-study to one taught day. Two notebooks were
merged, the rest were renumbered, and each was split into Part A and Part B. Use this table to
follow an older reference.

| Old file | New file | Old section: new section |
|---|---|---|
| `1_rates_and_compounding.ipynb` | `1_rates_discount_factors_and_forwards.ipynb` | 1: 1; 2: 2; 3: G1; 4: 3 (its chart is in G1); 5: G2 (its table of three conventions is now 4); 6: 5 and G8; 7: G7 |
| `2_zero_rates_forwards_and_interpolation.ipynb` | merged into the file above | 1: 6; 2: G3; 3: 7 and G4; 4: 8; 5: G5; 6: G6 |
| `3_classes_and_objects.ipynb` | `2_classes_and_objects.ipynb` | 1 to 6: unchanged; 7: G1; 8 and 9: 7 and G2; 10: 8 |
| `4_inheritance_bills_and_bonds.ipynb` | `3_inheritance_bills_and_bonds.ipynb` | 1 to 6: unchanged, except that the three price checks are G1 (the Day 1 check stays in section 3), `set_price` inside the class is G2, the check of the solver in section 4 is G5, and the worked examples of section 5 are G6; 7: G3; 8: G4 |
| `5_the_zero_curve_class.ipynb` | `4_the_zero_curve_class.ipynb` | 1: G1; 2: 1 and G2; 3: G3; 4: 2; 5: 3; 6: G4; 7: G5 |
| `6_bootstrapping_a_zero_curve.ipynb` | `5_bootstrapping_a_zero_curve.ipynb` | 1 to 3: unchanged; 4: G1; 5: 4; 6: 5; 7: G2; 8: 6, G3 and G4; 9: G4; 10: G5; 11: G6 |
| `7_duration_dv01_and_testing.ipynb` | `6_duration_and_dv01.ipynb` | 1 to 3: unchanged, except that the check and chart of the shift are G2 and the DV01 of a portfolio is G3; 4: G1; 5: 4 and G4; 6, 7 and exercise 5: `ai_session/AI_2_tests_first_and_context.ipynb` |

Exercise numbers changed in two notebooks, where the exercise done in class is now exercise 1. All
other exercises kept their numbers.

| Old exercises | New exercises |
|---|---|
| `1_rates_and_compounding.ipynb`: 1, 2, 3, 4, 5 | notebook 1: 2, 1, 3, 4, 5 |
| `2_zero_rates_forwards_and_interpolation.ipynb`: 1 to 5 | notebook 1: 6 to 10, in the same order |
| `5_the_zero_curve_class.ipynb`: 1, 2 | notebook 4: 2, 1 |

The modules, their public names and the data files kept their names.

## Licence

MIT. See [LICENSE](LICENSE).
