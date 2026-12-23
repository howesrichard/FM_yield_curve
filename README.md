# FM_yield_curve: bills, bonds and a zero curve built with classes

Teaching material for the Financial Modelling course. The notebooks introduce object-oriented
programming (classes, inheritance, polymorphism) by building bank bills, bonds, a zero curve and
a yield curve bootstrap in Python. It assumes you have completed `FM_intro`.

## Getting started

1. **Open this repository in a Codespace.** On the repository page click the green **Code**
   button, choose the **Codespaces** tab, then **Create codespace on main**.
2. **Install the libraries.** In the Codespace, open a terminal (menu **Terminal > New Terminal**)
   and run:

   ```bash
   pip install -r requirements.txt
   ```

3. **Open a notebook.** When VS Code asks for a kernel, choose **Python 3**.

### Graphviz (only for the class diagram)

`OVERVIEW_OF_CLASSES.ipynb` draws one diagram with Graphviz. This needs the Graphviz program as
well as the Python library of the same name, and the program cannot be installed with `pip`.
To install it in a Codespace run:

```bash
sudo apt-get update && sudo apt-get install -y graphviz
```

Without it the notebook still runs: the cell prints the class relationships as text instead of
drawing them. No other notebook uses Graphviz.

## What is in this repository

### Notebooks

| Notebook | What it covers |
|---|---|
| [0_OOP_intro_financial_instruments.ipynb](0_OOP_intro_financial_instruments.ipynb) | Classes and objects, built up through `CashFlows`, `Bank_bill`, `Bond` and `Portfolio` |
| [1_adding_a_zero_curve.ipynb](1_adding_a_zero_curve.ipynb) | The `ZeroCurve` class: zero rates, discount factors, interpolation, and the NPV of cash flows, bills, bonds and a portfolio |
| [2_curve_enhancement_bootstrap.ipynb](2_curve_enhancement_bootstrap.ipynb) | The `YieldCurve` class, which bootstraps a zero curve from the prices of bills and bonds |
| [OVERVIEW_OF_CLASSES.ipynb](OVERVIEW_OF_CLASSES.ipynb) | A reference summary of the six classes and how they relate |

The folder [time_value_of_money/](time_value_of_money/) holds four short notebooks on the
mathematics that notebooks 1 and 2 rely on:

| Notebook | What it covers |
|---|---|
| [1_intro_to_compound_frequency.ipynb](time_value_of_money/1_intro_to_compound_frequency.ipynb) | Compounding frequency and continuous compounding |
| [2_time_weighted_averages.ipynb](time_value_of_money/2_time_weighted_averages.ipynb) | Combining continuously compounded rates over consecutive periods |
| [3_exponential_interpolation.ipynb](time_value_of_money/3_exponential_interpolation.ipynb) | Exponential interpolation between two points on a curve |
| [4_discount_vs_atmat.ipynb](time_value_of_money/4_discount_vs_atmat.ipynb) | Discount factors and amounts at maturity |

### Modules

- [instrument_classes.py](instrument_classes.py): `CashFlows`, `Bank_bill`, `Bond` and `Portfolio`.
- [curve_classes_and_functions.py](curve_classes_and_functions.py): `ZeroCurve`, the `exp_interp`
  interpolation function, and `YieldCurve`.

Notebooks 1 and 2 import these modules. Other course repositories can install them with `pip`,
which is what [pyproject.toml](pyproject.toml) is for.

### Tests

The [tests/](tests/) folder holds tests for the two modules. Run them from the repository folder
with:

```bash
python3 -m pytest
```

### Labs

The labs for this part of the course are in the separate `FM_labs` repository.

## Conventions used in the code

- Time is measured in years from today, so a maturity of 0.25 is three months.
- Cash flows are seen from the buyer's side: the price paid is a negative amount at time 0.
- A bank bill yield is a simple interest rate: `price = face_value / (1 + ytm * maturity)`.
- A bond yield is compounded at the bond's coupon frequency, and a bond is valued on a coupon
  date (a whole number of coupon periods to maturity).
- Zero rates on a curve are continuously compounded.
- A curve always has a discount factor of 1 at time 0. Below its first point the zero rate is
  held at that point's rate. Beyond its last point the curve raises a `ValueError`.

## Licence

MIT. See [LICENSE](LICENSE).
