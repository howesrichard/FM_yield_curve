# Content review: FM_yield_curve

Reviewed 23 December 2026. Content reviewed is `main` as it stood before the review, called "the pre-review version" below. The findings were then acted on, and the status section directly below says what was done about each one. The findings themselves are kept as written, apart from small edits to wording that no longer applied, so that the record of what was wrong survives.

## Status after the rewrite (24 December 2026)

Every finding below was acted on. The work was done in three steps: a first pass of error fixes (commit `1c65943`); a rebuild of the whole repository (seven new notebooks, a third module `rate_tools.py`, `class_reference.md`, a data folder and a test suite); and a refit from self-study to one taught day, which merged the two rates notebooks, split every notebook into Part A (in class) and Part B (after class), and moved testing and AI use into an AI session. The table says what was done about each finding and where it is now; the finding text further down is kept, so its file names and cell numbers refer to the old files, most of which no longer exist.

Short names in this table: NB1 to NB6 are the notebooks (`1_rates_discount_factors_and_forwards`, `2_classes_and_objects`, `3_inheritance_bills_and_bonds`, `4_the_zero_curve_class`, `5_bootstrapping_a_zero_curve`, `6_duration_and_dv01`) and AI2 is `ai_session/AI_2_tests_first_and_context`; "s" is a section of Part A, "G" a section of Part B, and "ex" an exercise. "Done differently" means part of the finding was left as it was on purpose, and the row says which part and why.

Of the 96 findings, 88 are done, 8 are done differently and none is not done. Two of the fourteen decisions (7 and 8) do not apply to this version.

| ID | Status | What was done |
|---|---|---|
| E1 | Done | `requirements.txt` has no `math`; it lists ipykernel, numpy, pandas, matplotlib, scipy and pytest, and installs cleanly. |
| E2 | Done | A `ZeroCurve` always holds a discount factor of 1 at time 0 and raises `ValueError` beyond its last node (NB4 s1, tests). |
| E3 | Done | `npv` sums every (time, amount) pair, so repeated dates are all counted. NB4 G4 asserts that a portfolio's NPV equals the sum of its parts, and `test_portfolio_npv_equals_sum_of_instrument_npvs` pins it. |
| E4 | Done | NB4 s3 and G4 value each instrument under its own name on its own labelled line. |
| E5 | Done | The sentence is kept in NB4 G4 and is backed by the assert. |
| E6 | Done | README rewritten; every relative link was checked against the files. |
| E7 | Done | `OVERVIEW_OF_CLASSES.ipynb` deleted and replaced by `class_reference.md`. |
| E8 | Done | No Graphviz. `images/class_diagram.png` is committed and is drawn by `tools/make_class_diagram.py` with matplotlib. |
| E9 | Done | No notebook writes to the repository root. NB6 (exercise 4) and AI2 write their practice files to `output/`, which is gitignored. |
| E10 | Done | `matplotlib` is in `requirements.txt`; every notebook imports in one cell near the top. |
| E11 | Done | No `inplace=True` anywhere; no warnings in any stored output. |
| E12 | Done | `Bond` works with any whole number of coupon periods (a 1.5-year bond is used in NB5 G1 and s4) and rejects part periods. |
| E13 | Done | `bootstrap()` empties the curve, sorts the instruments, rejects two instruments with one maturity, and raises an error that names the date when a bond has a cash flow beyond the curve (NB5 G2). The general method is NB5 G5 and exercise 5. |
| E14 | Done | Nodes are kept sorted, a repeated maturity replaces the node, values outside the curve raise `ValueError`, and getters return Python floats. `exp_interp` checks its inputs. |
| E15 | Done | NB4 s1 uses the module's `ZeroCurve`. A separately named `MiniCurve` draft is built in NB4 G1, after class; there is no second copy of the class. |
| E16 | Done | `Bond.set_price` finds the yield with `scipy.optimize.brentq` (taught in NB3 s4, written into the class in NB3 G2), so both classes price from a yield and find a yield from a price. |
| E17 | Done | Constructors price the instrument, every setter rebuilds the cash flows, and an instrument remembers whether its yield or its price was quoted (NB3 s2; the remembering is NB3 G3). |
| E18 | Done | `Bond.set_ytm` prices as a sum of discounted cash flows, so a zero yield needs no special case (a test pins 113.50). |
| E19 | Done | NB1 G8 carries the corrected reciprocal note (1 / 0.96 = 1.041667). |
| E20 | Done | `ZeroCurve.pv` added beside `npv`; NB4 s3 defines present value and net present value and interprets the sign. |
| E21 | Done | Diagram redrawn: solid arrows from child to parent for inheritance, labelled dashed arrows for the other relationships. |
| E22 | Done | NB1 s8 says what log-linear interpolation does give (constant forward rates between nodes). NB1 G5 and NB5 G4 add that the forward rate jumps at the nodes. The forward staircase is plotted in NB1 G5, NB4 G3 and NB5 G4. |
| E23 | Done | Wording is "the discount factor at time 0 is 1"; `get_zero_rate(0)` returns the first node's rate (NB1 G6, NB4 s1). |
| G1 | Done | NB2 s1 to s4 build up to a class in steps: objects already used, a three-attribute class, two instances, then `self`. |
| G2 | Done | `zip` is taught in NB1 s6, `enumerate` in NB2 G2, `isinstance` in NB3 s5 and s6, and `type(x).__name__` in NB3 G6. |
| G3 | Done | NB3 s1 shows the `AttributeError` that follows from leaving out `super().__init__()`. |
| G4 | Done | `__repr__` is taught in NB2 s5 and every module class has one. |
| G5 | Done | Overriding is taught in NB3 s2 with `set_cash_flows`, and practised in NB3 ex 1 and in Day 3 Lab 1. |
| G6 | Done | NB1 s2: simple interest, the bank bill formula, yield to maturity. |
| G7 | Done | NB3 s3 builds the bond price as a sum and checks it against Day 1's 926.40; NB3 G1 adds the annuity formula and a par bond. |
| G8 | Done | Forward rates: NB1 s7 and G4, `rate_tools.forward_rate`, `ZeroCurve.get_forward_rate` (NB4 G2), staircase plots, and exercises in NB1 and NB4. |
| G9 | Done | Each term is defined where it is first used, and the README has a glossary. |
| G10 | Done | Curves are plotted in NB1, NB4, NB5 and NB6. |
| G11 | Done | NB5 s6 builds a curve from Reserve Bank of Australia yields for 16 December 2026, committed in `data/` with their source recorded in `data/README.md`. |
| G12 | Done differently | Bills are priced by days on actual/365 (NB1 s2, `BankBill(days=...)`). DV01 and duration are NB6 s1 to s3 and G1. Accrued interest, clean and dirty prices and the Australian Government bond formula were not added: they are named as out of scope in the simplification boxes (NB3 G4, NB5 G6, README), which is Decision 14 option (b). |
| G13 | Done | NB3 s6 switches to the module's classes and NB3 G3 compares them with the notebook's, with the "restart the kernel" rule. |
| G14 | Done differently | Taught, not removed. NB2 G2 shows an exact-match lookup failing (`0.1 * 3` is not `0.3`) and NB4 G5 repeats the caution. The curve's getters interpolate, so a near miss still gets the right value; `CashFlows.get_cash_flow` still matches exactly and returns `None` on a near miss. |
| G15 | Done | NB2 G1 says plainly what getters and setters do and do not protect. |
| G16 | Done | `tests/` holds 119 tests; `pytest` is taught in the first section of AI2. |
| G17 | Done | NB5 s5 checks that the curve reprices every input to zero; NB5 s6 and G4 tabulate, plot and use the curve. |
| G18 | Done | NB1 s4 has a table of today's conventions and NB1 G2 the conversion functions; the basis of each kind of rate is stated where it is used. |
| G19 | Done | Par yields: NB5 G4, with par, zero and forward curves on one chart. |
| G20 | Done | NB1 G2 and `rate_tools.py`: conversions between any two bases, with docstrings and tests. |
| S1 | Done | One numbered sequence, 1 to 6, and one AI session. |
| S2 | Done | The rates notebook comes first; each notebook's "Before you start" names what it needs. |
| S3 | Done | Discount and accumulation factors are defined in NB1 s5, before interpolation in NB1 s8. |
| S4 | Done | The four time-value notebooks were merged into two, and in the refit into one (NB1). |
| S5 | Done | The module classes are a superset of the notebook classes, and NB3 G3 asserts that the two give the same prices and cash flows. |
| S6 | Done | No notebook holds its own copy of `ZeroCurve` or `exp_interp`. |
| S7 | Done | `Portfolio` is NB3 s6, before the notebook's single recap. |
| S8 | Done | NB5 s2 and s3 bootstrap by hand, one step per cell, before the class does it (s4). The second bond by hand is NB5 G1. |
| S9 | Done | `class_reference.md`, linked from the README. |
| P1 | Done | README rewritten for a taught day: who it is for, what comes before, outcomes, run sheet, contents, set-up, glossary. |
| P2 | Done | Every notebook opens with learning objectives, an "In class today" box and "Before you start". |
| P3 | Done | Every notebook has several predictions to make before running a cell, a short hands-on step or exercise in class, and exercises with collapsed solutions. |
| P4 | Done | Classes are taught over two notebooks (NB2, NB3), each term where it is demonstrated. |
| P5 | Done | NB2 s2 starts from the problem that classes solve, before any syntax. |
| P6 | Done | NB3 s6 names both relationships (is-a and has-a); `Portfolio.add_instrument` added. |
| P7 | Done | NB3 s6 says the cash flow list is not netted; netting by date is NB3 ex 4. |
| P8 | Done | NB4 s1 shows the curve's rules one cell at a time, with labelled output. |
| P9 | Done | NB4 s2, s3 and G4: every output is labelled and interpreted. |
| P10 | Done differently | NB2 G1 teaches the trade-off and the notebooks read attributes directly. The getters and setters stay in the module because older code and the labs call them. |
| P11 | Done | No analogy boxes; plain sentences. |
| P12 | Done | NB5 s2 to s6 work the bootstrap equation with numbers and show the result as a table and a chart. |
| P13 | Done differently | Every example passes `frequency` and most bonds are semi-annual. The default stays `frequency=4`, because changing it would change the result of older calls. |
| P14 | Done | The time-value material (NB1) has objectives, worked examples and ten exercises. |
| P15 | Done | NB1 G3 shows how continuously compounded rates for back-to-back periods combine, weighted by time. |
| P16 | Done | NB1 s1 and G1 use a dictionary of frequencies and one term for each idea. |
| P17 | Done | Module, class and method docstrings throughout; `pycodestyle --max-line-length=100` and `pyflakes` report nothing. |
| P18 | Done differently | NB5 is named for bootstrapping a zero curve. The class keeps the name `YieldCurve`, explained in NB5 s4, because older code imports it. |
| P19 | Done | Every notebook was executed from a fresh kernel, top to bottom; the stored outputs are those outputs (apart from folder names in some tracebacks, see below). |
| P20 | Done | NB1 s8 and NB4 s1 describe the method as a constant forward rate between nodes. |
| P21 | Done | NB5 opens with "what trades, and what is quoted, is yields", and makes no claim about what is or is not published. |
| P22 | Done | The unsupported lists of applications are gone; duration is taught in NB6. |
| X1 | Done differently | Notebooks are named `N_snake_case.ipynb`. The module file names are unchanged because the labs import them. |
| X2 | Done differently | `BankBill` is the name used in every notebook and in `repr`; it is a second name for the class, which is still written `class Bank_bill` so that older code keeps working. |
| X3 | Done differently | `get_accumulation_factor` added and used; `get_AtMat` and the `AtMats` attribute stay for older code. |
| X4 | Done | One fixed form of import line in every notebook. |
| X5 | Done | Stray comments removed. |
| X6 | Done | Comments agree with the code. |
| X7 | Done | The stray `+` is gone; `Portfolio` builds its cash flows in a private helper. |
| X8 | Done | No imports without a use. NB6 imports `ZeroCurve` for exercise 3 and says so. |
| X9 | Done | Comments rewritten; column names are consistent (`maturity`, `amount`, `zero_rate`, `discount_factor`). |
| X10 | Done | Text rewritten; each cell was read for typing errors. No spell-checker was run. |
| X11 | Done | Australian spelling; "cash flow" as two words. |
| X12 | Done | One title and numbered sections in every notebook; Part A and Part B are marked with their own headings. |
| X13 | Done | "Standard library" is used only for modules that are in it. |
| X14 | Done | Negative money prints as `-$100.00`. |
| X15 | Done | `tabulate` is not used. |
| X16 | Done | `pyproject.toml` has real metadata, `requires-python = ">=3.10"` and the two libraries the modules import; `pip install` of the repository was tested in a clean environment. |
| X17 | Done | `.gitignore` covers `.venv/`, `*.egg-info/`, `.env`, `output/`, caches and build folders, and no longer ignores the class diagram. |
| X18 | Done | Double quotes in all code. |
| X19 | Done | README boilerplate removed. |
| X20 | Done | Titles and wording corrected in the README and `class_reference.md`. |
| X21 | Done | Descriptive object names. |
| X22 | Done | f-strings only. |

The fourteen questions under "Decisions needed" were settled as follows.

| Decision | Status | Outcome |
|---|---|---|
| 1 | Done | Both: object-oriented programming is the method and a bootstrapped zero curve is the product. |
| 2 | Done differently | Option (b) gave seven notebooks in one sequence with a reference page. The refit to a taught day merged the first two, so there are six, and an AI session. |
| 3 | Done | Exercises with collapsed solutions in every notebook. The labs stay in `FM_labs`. |
| 4 | Done | Option (a): a committed image, corrected. |
| 5 | Done differently | Old names stay and keep working; PEP 8 names are added beside them and used in the notebooks. |
| 6 | Done | The portfolio keeps a plain list; netting is an optional exercise. |
| 7 | Not applicable | Does not apply to this version. |
| 8 | Not applicable | Does not apply to this version. |
| 9 | Done | Real Reserve Bank of Australia yields, committed with their date and source. |
| 10 | Done | Tests added, and taught in AI2. |
| 11 | Done | This is Day 3 of six. It assumes Days 1 and 2 and teaches classes from nothing. |
| 12 | Done | The curve holds time 0 with a discount factor of 1, is flat in the zero rate before its first node and raises an error beyond its last. |
| 13 | Done | The minimum fix in the class; the general method as after-class material (NB5 G5, ex 5). |
| 14 | Done | Option (b): bills by days on actual/365 and a stated list of simplifications. |

### Changes that older code will notice

`FM_labs` uses this repository's modules. For the delivery plan (24 December 2026) the three lab solutions were run against the rebuilt modules and ran without an error. Every name that could be imported before can still be imported (including `np` from `curve_classes_and_functions`), and notebooks written for the old modules still run. The behaviour below is different from the modules in the pre-review version, in each case because the old behaviour was one of the errors above.

1. Constructors price: `Bank_bill(ytm=0.05).price` is 98.7654, not 100, and `Bank_bill(price=98)` has a yield (E17).
2. After a yield has been quoted, changing the maturity, face value, coupon or frequency reprices at that yield. After a price has been quoted, the price is kept and the yield is recalculated (E17).
3. Cash flow lists are built automatically, and `set_cash_flows()` replaces the list instead of appending to it (E13, E17). Cash flows added by hand to an instrument are lost at the next rebuild.
4. A `ZeroCurve` always starts with the time-0 node, so `maturities`, `zero_rates`, `AtMats`, `discount_factors` and `get_zero_curve()` have one more leading element for curves built by hand, and `get_zero_rate(0)` is the first node's rate, not 0 (E2, E23). `get_nodes()` leaves time 0 out.
5. A maturity beyond the last node raises `ValueError`; nodes are sorted and a repeated maturity replaces the node (E14).
6. `npv` counts every cash flow on a repeated date (E3), so portfolio NPVs differ from the old printed answers.
7. `bootstrap()` empties the curve first, sorts the instruments and rejects two instruments with one maturity (E13).
8. `Bond` rejects part coupon periods, a coupon of 1 or more or below 0, a face value that is not positive and a frequency that is not a positive whole number. `Bank_bill` rejects a face value or maturity that is not positive. `add_cash_flow` rejects a negative maturity.
9. `Bond(price=95).get_ytm()` is the solved yield (it was 0). A bond given neither a yield nor a price is priced at its face value, and its `get_ytm()` is its coupon rate (it was 0).
10. `exp_interp` raises `ValueError` outside the range of `xs`.
11. Interpolated getters return a Python `float`, not a `numpy.float64`.

### Not done, or done differently

- **G12, market detail left out on purpose**: accrued interest, clean and dirty prices, the Australian Government bond pricing formula, business-day adjustment, and separate curves for bank and government paper. Each is named in the simplification boxes.
- **G14, exact matching**: `CashFlows.get_cash_flow` still matches a maturity exactly. The behaviour is taught as a caution.
- **P10, P13, P18, X1, X2, X3, older names and defaults**: getters and setters, the default `frequency=4`, the class name `YieldCurve`, the module file names, `class Bank_bill`, and `get_AtMat` with `AtMats` all stay, because the labs and older code use them. The preferred names are added beside them.
- **Redistribution of the Reserve Bank of Australia data** in `data/`: the source and retrieval date are recorded in `data/README.md`, with the provider's terms to check before redistributing.
- **The tag `v1.0.0`**, which the README's install line needs, is created when this version is released.
- **`FM_labs`**: the three Day 3 labs have been revised to the newer style (constructors with arguments, no `set_cash_flows()` calls) and run on these modules.
- **The ASX guide's second worked value.** The guide prints $24,665,495.33 for a $25,000,000 bill at 5.50% for 90 days. Its own formula gives $24,665,495.3372, which rounds to $24,665,495.34, so that figure is not used as a check. The value that is used, $987,821.38, agrees to the cent.

### How the rewrite was checked

The rebuild (before the refit):

- `python -m pytest`: 119 tests passed. The modules and tests were clean under `pycodestyle --max-line-length=100` and `pyflakes`.
- Each of the seven notebooks then in the repository was executed from a fresh kernel with `jupyter nbconvert --execute` and no `--allow-errors`, and every collapsed solution was executed on a copy.
- Two rounds of independent verification recomputed the printed numbers without importing the repository's modules, compared the data files with the Reserve Bank of Australia tables they were built from, and checked the Silicon Valley Bank figures (now NB6 s4) against the two Federal Reserve pages cited there.

The refit from self-study to one of six taught days, with two rounds of independent verification. Locations are in the final notebooks:

- **The refit.** The seven self-study notebooks became six, each split into Part A (in class) and Part B (after class), and testing and AI use moved to the AI session. The three sample answers in `ai_session/samples/` were run against the session's tests: one passes three, one fails two, one fails three, as notebook AI2, Part A, section 6 says. `pip install` of the repository was repeated in a clean environment.
- **Verification round 1** (by a reviewer who wrote none of the material). Every notebook was executed whole and as Part A alone, every cell was compared with the version before the refit, and the timetable was estimated slot by slot. It found no lost or wrong finance content. A fix round then moved notebook 4, Part A, section 1 to before lunch; added short hands-on steps in notebook 1 (Part A, section 8), notebook 3 (Part A, sections 2 and 4), notebook 5 (Part A, section 5) and notebook 6 (Part A, section 2); had participants write a test themselves in AI2 (Part A, section 2); corrected pointers and wording; and added `tools/check_in_class_path.py` and `tools/check_pointers.py`.
- **Verification round 2** (independent again). It confirmed those fixes; executed every notebook whole and as Part A alone, and every collapsed solution; and recomputed the values of the new hands-on steps without the course classes. It found no regression, and one thing to improve: the day had 7 minutes in hand.
- **After round 2.** Nine passages moved, unchanged apart from headings and linking sentences, from Part A to Part B, which gives the day 28 minutes in hand: the chart of the approach to continuous compounding (now notebook 1, Part B, G1); the reciprocal slip and the charts of the two factors (notebook 1, Part B, G8); the rejected cash flow (notebook 2, Part B, G2); the check of `brentq` against a formula (notebook 3, Part B, G5); the polymorphism examples (notebook 3, Part B, G6); the forward chart and "Reading the curve" (notebook 5, Part B, G4); and the check and chart of the parallel shift, "DV01 adds up" and the balance-sheet illustration (notebook 6, Part B, G2, G3 and G4). The smaller points of round 2 were fixed at the same time. This last step was checked by its editor and not by a third independent round.
- **Checks repeated on the final version.** `python -m pytest`: 119 tests pass. The six notebooks and AI2 were executed from a fresh kernel, whole and as copies cut off at the Part B heading, with no `--allow-errors`; the only errors are in cells tagged `raises-exception`, and the failing `pytest` reports in AI2 are deliberate. AI2 was executed in a copy at `/workspaces/FM_yield_curve`, the path in a Codespace. Every pointer to a section, an exercise or a file resolves. A comparison of the cells before and after the moves found none missing.
- **Not checked**: a real Codespace, GitHub Copilot itself, Python versions other than 3.13, and the timings with a class.

---

## The review

This report merges two independent reviews of the same commit:

- a **content review** (runnability, pedagogy, sequencing, polish), which executed every notebook, and
- a **finance and mathematics review**, which recomputed every stored number with independent scripts.

A third pass (the **merge check**) re-ran the points where the two reviews overlapped or appeared to differ, recomputed the NB1 valuations from first principles, and checked the Australian market-convention statements against sources. Where a finding was reported by both reviews it appears once, with the most precise evidence from each. The appendix maps every original finding ID to its ID here.

Findings use the FM_intro scheme: E errors, G gaps, S sequencing, P pedagogy, X polish. Cell numbers are 0-based indexes into the notebook's cell list.

**Labs.** The labs and the tutorial for this week were moved to a separate repository, `FM_labs`, before the review. `FM_labs` was not available and was **not reviewed**. It installs this repository through `pyproject.toml`, so every rename or API change proposed here has to be made there as well.

File short names used below:

| Short name | File |
|---|---|
| NB0 | `0_OOP_intro_financial_instruments.ipynb` (30 cells) |
| NB1 | `1_adding_a_zero_curve.ipynb` (20 cells) |
| NB2 | `2_curve_enhancement_bootstrap.ipynb` (5 cells) |
| OV | `OVERVIEW_OF_CLASSES.ipynb` (12 cells) |
| TVM1 | `time_value_of_money/1_intro_to_compound_frequency.ipynb` (10 cells) |
| TVM2 | `time_value_of_money/2_time_weighted_averages.ipynb` (12 cells) |
| TVM3 | `time_value_of_money/3_exponential_interpolation.ipynb` (10 cells) |
| TVM4 | `time_value_of_money/4_discount_vs_atmat.ipynb` (12 cells) |
| `instrument_classes.py`, `curve_classes_and_functions.py` | the two modules |

## How this was checked

### Content review

**Read in full.** Every cell (markdown, code and stored output) of all eight notebooks; both `.py` modules; `README.md`, `requirements.txt`, `pyproject.toml`, `.gitignore`, `CODEOWNERS`, `LICENSE`. There is no `.devcontainer`, no `.github`, no tests, no data files and no images in the repository.

**Ran.** On a copy outside the repository, fresh virtual environment, Python 3.13.18 (the students' Codespaces image was Python 3.14.2 at last check; nothing here is version-sensitive between the two).

1. `pip install -r requirements.txt`: **fails, installs nothing** (see E1). Exact error: `ERROR: Could not find a version that satisfies the requirement math (from versions: none)` / `ERROR: No matching distribution found for math`. `pip list` afterwards shows only `pip`.
2. Removed the `math` line and installed the rest: pandas 3.1.2, numpy 2.5.5, tabulate 0.10.0, pytest 9.2.0. Added jupyter, nbconvert and ipykernel (not in requirements).
3. **Run A, requirements only (minus `math`)**: every notebook executed with `jupyter nbconvert --to notebook --execute --allow-errors`.
   - NB0, NB2: clean.
   - NB1: no errors; four `Pandas4Warning` deprecation warnings (cells 6, 12, 14, 16; see E11).
   - OV cell 11: `ModuleNotFoundError: No module named 'graphviz'`.
   - TVM1 cell 3, TVM2 cell 3, TVM3 cell 2, TVM4 cell 2: `ModuleNotFoundError: No module named 'matplotlib'`, then cascading `NameError`s (TVM1 cell 5; TVM2 cells 4, 5, 8; TVM3 cell 6; TVM4 cell 10).
4. `pip install matplotlib graphviz` (graphviz 0.21 is only the Python wrapper). OV cell 11 then fails with `ExecutableNotFound: failed to execute PosixPath('dot'), make sure the Graphviz executables are on your systems' PATH`.
5. `apt-get install -y graphviz` failed the first time with `E: Package 'graphviz' has no installation candidate`; it worked after `apt-get update` (graphviz 2.42.2, `dot` 2.43.0). **What a student needs for OV:** `sudo apt-get update && sudo apt-get install -y graphviz` and `pip install graphviz`. None of this is documented anywhere in the repository.
6. **Run B, all dependencies present**: all eight notebooks execute top to bottom with no errors. Text outputs match the stored outputs exactly in every cell (the only differences are the module path in NB1 cell 10 and figure pixel sizes). So the stored outputs are genuine, including the wrong numbers described in E2 to E4.
7. Running OV leaves an untracked `class_diagram.png` in the repository root (see E9).
8. `pip install -e .` works (pyproject) and leaves an untracked `fm_yield_curve.egg-info/` folder.
9. `pytest`: `collected 0 items ... no tests ran`. `pytest` is in requirements but the repository has no tests.
10. Modules imported and exercised directly with a probe script, about 40 cases; results are quoted in the findings. No warnings from the modules under `-W default`.
11. `pycodestyle --max-line-length=100` on the two modules: 47 findings (31 W293 whitespace on blank lines, 6 E302, 4 E501 with the longest line 148 characters, 3 E231, 2 W291, 1 E127).
12. Links: every relative link in `README.md` tested against the file tree; every file name mentioned in a notebook tested. The only URLs in the repository are two github.com links to the owner's own profile and repository; they were not fetched.
13. Prerequisites: searched the reviewed FM_intro notebooks for each construct used here (`class`, `__init__`, `super()`, `enumerate`, `zip`, `.index(`, `importlib`, matplotlib calls, and so on).

**Limits.** The Codespaces default image itself was not available, so "what a Codespace student sees" is inferred from the FM_intro review plus these runs.

### Finance and mathematics review

Every markdown cell, code cell and stored output of the eight notebooks and both modules was read. Every stored number was recomputed with independent scripts: bond prices as an explicit sum of discounted flows instead of the annuity formula; curve values from a separately written interpolator that is linear in `r*t`; the bootstrap by hand. The two modules were copied outside the repository and exercised with edge-case tests.

**Not verified by the finance review.**

- Plots (TVM1 cell 5, TVM2 cell 8, TVM3 cell 6, TVM4 cell 10, OV cell 11): the generating code was read and checked, but the stored images were not rendered and inspected by the finance reviewer. (The content review rendered them in Run B and found no errors, but did not check them against the mathematics.)
- The finance reviewer did not re-execute the notebooks end to end; that was done in the content review (Run B above).
- Files outside this repository: the labs in `FM_labs`, and the tutorial and `object_oriented_programming/` notebooks that the README names but that do not exist.

### Merge check

Run in a fresh virtual environment (numpy 2.5.5) on copies of the two modules, plus a pure-Python calculation that does not import the course code. Results:

- **Re-ran and confirmed** the overlapping findings: E2, E3, E4, E12, E13, E14, E16, E17, E18, E19, E23, and the figures quoted in G10, G12, G17, G19 and P15. Every number quoted by either review was reproduced, with one correction (E14: a single-node curve returns `nan` only below its node; above it the result is `IndexError`).
- **NB1 valuations recomputed from first principles**: see "The NB1 portfolio NPV" below.
- **Market conventions**: see "Australian market conventions: what was confirmed" below.

### Where the two reviews differed, and what the merge check found

| Point | Content review | Finance review | Merge check |
|---|---|---|---|
| Correct value of the NB1 portfolio NPV printed as -3199.38 | "13.911" on the same (flawed) curve, "38.507" with a time-0 node | "13.91" from the same class, "38.51" with DF(0) = 1 | Not a disagreement of fact: both reviews give both figures, and each answers a different question. 13.911 fixes only the summation bug; 38.507 fixes the summation bug and the short end of the curve. Full table below. |
| Out-of-order curve nodes | "an out-of-order curve raised `IndexError`" | "returns 0.941765 (correct 0.946485) with no error" | Both happen. The outcome depends on the node order and the maturity asked for. With nodes added 2, 1, 3 the merge check got silent wrong values at 0.5, 1.5 and 2.5. The silent case is the more serious one. |
| Single-node curve | not tested | "returns `nan` with a runtime warning for any other maturity" | Partly right: `nan` (with `RuntimeWarning: invalid value encountered in scalar divide`) for a maturity **below** the node; `IndexError` for a maturity **above** it. |
| E20 and E22 marked "for the specialist" in the content review | Wording to be confirmed | Confirmed independently (the "PV" label is an NPV; exponential interpolation gives piecewise-constant forwards) | Resolved: both stand as errors. |
| 1-year bootstrapped zero rate | 6.89% | 6.895% | Same number at different rounding: 6.8949%. |
| Australian Government bond formula | not discussed | written as `P = v^(f/d) * [g*(c + a_n) + 100*v^n]` | The source found writes it as `P = v^(f/d) * (c + g*a_n + 100*v^n)` with `c` the dollar amount of the next coupon (g or 0). The two are the same formula if the reviewer's `c` is read as 1 or 0. See the conventions section. |

### The NB1 portfolio NPV

NB1 cell 18 prints `The PV of the portfolio is : -3199.380819599886`. The portfolio is four instruments, each bought at its own quoted yield and then valued on the NB1 zero curve (continuously compounded zero rates of 1.25%, 1.5%, 2.5%, 3.5%, 4.5% at 0.5, 1, 2, 3, 4 years). The number is the sum of all cash flows times discount factors, including the purchase price at time 0, so it is an NPV, not a PV (E20).

Two independent bugs affect it (E2 and E3). The table gives the value under each combination, computed twice: with the course classes, and with a pure-Python calculation written for the merge check. The two agree to six decimal places in every row.

| Summation bug (E3) | Curve below the first node (E2) | Portfolio NPV | What it is |
|---|---|---|---|
| present | wrap-around: DF(0) = 1.018745, DF(0.25) = 1.006180 | **-3199.3808** | What the notebook prints. |
| present | time-0 node added: DF(0) = 1, DF(0.25) = 0.996880 | -3119.0358 | Fixing only the curve. Still meaningless. |
| fixed | wrap-around, as above | **13.9111** | Fixing only the summation. Equals the sum of the four instrument NPVs that the same class returns. Still wrong, because cash today is multiplied by 1.0187. |
| fixed | DF(0) = 1; flat 1.25% zero rate from 0 to 0.5 years | **38.5067** | Both bugs fixed. This is what the code gives after `zc.add_zero_rate(0, 0)`, because log-linear interpolation between DF(0) = 1 and the 0.5-year node is a flat 1.25% rate. |
| fixed | DF(0) = 1; zero rate extrapolated linearly below 0.5 years (1.125% at 0.25) | 38.5441 | Both bugs fixed, a different short-end rule. |

So: **13.91 is the answer to "what would the notebook print if only `npv` were fixed"; 38.51 is the correct value**, on the assumption that the curve is flat at the first node's zero rate between today and six months. That assumption is the natural one for this code (it is what adding a time-0 node produces, and what the bootstrap already does). The curve has no information below 0.5 years, so the last digit or two depends on the short-end rule: 38.51 under the flat rule, 38.54 if the zero rate is extrapolated linearly. Only the two cash flows at 0.25 years (100 from the bill, 20 from the quarterly bond) are affected by the choice. No extrapolation past the last node is involved; the longest cash flow is at 2 years.

Instrument by instrument (both bugs fixed, flat 1.25% short end, and for comparison the value the class returns today):

| Instrument (as built in NB1) | Price paid | Class today (wrap-around) | Correct (flat short end) | Linear-extrapolated short end |
|---|---|---|---|---|
| `my_bank_bill`: 0.25 years, 6% simple yield, face 100 | 98.5222 | 0.2490 | **1.1658** | 1.1970 |
| `my_bond`: 1 year, 5% semi-annual coupon, 5% yield, face 100 | 100.0000 | 1.5839 | **3.4584** | 3.4584 |
| `bank_bill_2`: 0.5 years, 7% simple yield, face 100 | 96.6184 | 0.9475 | **2.7586** | 2.7586 |
| `my_bond_2`: 2 years, 8% quarterly coupon, 4% yield, face 1000 | 1076.5168 | 11.1307 | **31.1239** | 31.1301 |
| Sum | | 13.9111 | **38.5067** | 38.5441 |

The single-instrument figures quoted by the finance review (bill 1.166, bond 3.458, `my_bond_2` 31.12) are confirmed. By hand: bill = -98.5222 + 100 x e^(-0.0125 x 0.25) = -98.5222 + 99.6880 = 1.1658; bond = -100 + 2.5 x 0.993769 + 102.5 x 0.985112 = 3.4584. The bond figure does not depend on the short-end rule, because its only flow before 0.5 years is the price at time 0.

### Australian market conventions: what was confirmed

The finance review stated several Australian conventions from memory. The merge check tried to confirm each against a primary source.

| Statement | Result | Source |
|---|---|---|
| Bank bills are priced on a simple-interest yield basis: `P = F / (1 + y * d/365)` | **Confirmed.** "Australian convention uses simple interest to determine the interest cost"; formula given as `P = Face value x 365 / (365 + yield x days to maturity / 100)`, which is the same expression. | ASX, *Interest Rate Derivatives Price and Valuation Guide* (© 2025), section on bank bills: `https://www.asx.com.au/content/dam/asx/participants/derivatives-market/ird/ird-pricing-guide.pdf` (fetched and read 23 December 2026) |
| Day count for bills is actual/365 | **Confirmed.** "Bank Bills are priced on an actual/365 basis"; "the Australian convention is to use a 365 rather than a 360 day year". | Same ASX guide |
| US bills are quoted on a discount basis, unlike Australian bills | **Confirmed.** "the US convention uses simple discount where the interest rate is applied to the future value or face value". | Same ASX guide |
| A 90-day bill at 5% on $1m face is worth $987,821.38 (against $987,654.32 using 0.25 years) | **Confirmed.** The ASX guide's own worked example gives $987,821.38 for exactly these inputs. The 0.25-year figure and the $167.06 difference were recomputed. | Same ASX guide; merge-check calculation |
| Australian Government bonds pay semi-annual coupons and are priced per $100 face with `v = 1/(1+i)`, `i` = annual yield / 200, a fractional first period `f/d`, and an annuity over `n` half-years | **Confirmed**, in the form `P = v^(f/d) * (c + g*a_n + 100*v^n)`, where `c` is the interest payment (if any) per $100 at the next interest date, `g` the half-yearly coupon, `a_n = (1 - v^n)/i`. The ASX guide attributes the formula to the Reserve Bank of Australia. The finance review's notation `g*(c + a_n)` is equivalent if its `c` is 1 (cum interest) or 0 (ex interest). | Same ASX guide, section "Australian Treasury Bonds". The RBA page `https://www.rba.gov.au/mkt-operations/resources/tech-notes/pricing-formulae.html` was fetched: it gives no formula and refers readers to the AOFM website. |
| On a coupon date the formula reduces to the textbook annuity formula used in `Bond.set_ytm` | **Confirmed by algebra** at the merge: with `f = d` and `c = g`, `P = v*(g + g*a_n + 100*v^n) = g*a_(n+1) + 100*v^(n+1)`. | Merge-check derivation from the sourced formula |
| Ex-interest period for Treasury Bonds is 7 days | **Not confirmed against a source.** The AOFM pages (`aofm.gov.au/securities/treasury-bonds`) returned HTTP 403 or timed out. A search-engine summary of those pages says "seven calendar days", which is consistent, but the page itself was not read. | None read directly |
| Price is rounded to 3 decimal places | **Not confirmed against a source.** The ASX worked example shows a price to three decimals (113.302), which is consistent, but no rounding rule was read. | None read directly |
| Bank bills carry bank credit and price off BBSW; in practice bills go with swaps, and Treasury Notes with government bonds | **Partly confirmed.** The ASX guide confirms that 90-day bank bill futures settle against 3-month BBSW. The statements about credit and about which instruments are combined in which curve are **not confirmed against a source**. | Same ASX guide for the BBSW link only |

None of the unconfirmed items changes a finding; they affect only what is written into the teaching text when G12 and P18 are acted on. Before that text is written, the AOFM Treasury Bonds page should be read by someone who can open it.

## Overall assessment

The repository is small (three main notebooks, four short time-value-of-money notebooks, one overview notebook, two modules) and the core idea is good: teach classes by building bills, bonds, a zero curve and a bootstrap. The formulas taught are right. The bootstrap reprices its four input instruments to exactly zero in the one configuration the notebook uses (confirmed by both reviews and again at the merge). NB0 is a readable first pass at OOP using finance objects.

It is not yet in a state a student could work through alone, for six reasons.

1. **Setup is broken.** `requirements.txt` cannot be installed at all, and it omits matplotlib (needed by all four TVM notebooks) and graphviz (needed by OV, plus a system binary). The README's getting-started section is a local clone plus `jupyter notebook`, not Codespaces.
2. **The README describes a different repository.** Seven of its notebook links point to files that do not exist, and it omits the three notebooks that are now the main content. Its "recommended learning path" cannot be followed.
3. **Every valuation printed in NB1 after cell 12 is wrong.** The demonstration curve has no time-0 point and the interpolation silently wraps around, giving a discount factor above 1 for cash today. The portfolio NPV is also wrong through a second, independent bug (repeated dates), printing -3,199.38 where the correct value is about 38.51 (13.91 if only the second bug is fixed; see the table above). One line values the wrong bond. The notebook then tells students the results are "correct".
4. **The curve and bootstrap code fails, sometimes silently, outside a very narrow set of inputs.** Nodes added out of order give wrong interpolated values with no error; a semi-annual curve past one year cannot be built at all; the course's own NB1 portfolio cannot be bootstrapped because it is assembled in descending maturity order.
5. **There is no practice.** No objectives, no predict-the-output prompts, no exercises and no recap in any notebook. The one tutorial (Forward Bank Bill) and the labs were moved to `FM_labs`; the README still points to the tutorial.
6. **It assumes more Python than FM_intro teaches, and it is a weak code model.** FM_intro does not teach classes at all, so NB0 carries the whole load; it introduces nine OOP terms in one sitting with a 30-line first class. The code that students are told to "inspect" uses a non-PEP 8 class name (`Bank_bill`), Java-style getters and setters, constructors that accept a yield but do not price, float-equality lookups, and module files with no docstrings and joke comments.

On the finance side, three things stand out beyond the wrong numbers. The text repeatedly claims that exponential interpolation gives smooth forward rates, which is the opposite of what it does (E22). Three different rate conventions (simple, coupon-frequency compounding, continuous) share the words "rate" and "yield" with no statement of basis (G18). And for a "yield curve" week, **no yield curve is ever plotted**, no real market data is used, and forward rates and par yields are never defined, although the old tutorial and the labs rely on forwards.

Counts: 23 E, 20 G, 9 S, 22 P, 22 X (96 findings, merged from 90 in the content review and 30 in the finance review).

---

## E: Errors

Ordered roughly by how badly they block or mislead a student. "Checked" says how the finding was verified: **Ran** means by executing code; **Read only** means by reading. "Merge" means it was re-run during the merge check.

| ID | Where | Issue | Why it matters | Suggested fix | Checked |
|---|---|---|---|---|---|
| E1 | `requirements.txt` line 3: `math` | `math` is part of the standard library, not a pip package. `pip install -r requirements.txt` aborts with `No matching distribution found for math` and installs **nothing** (pip is all-or-nothing). | The first command in the README fails. The student has no pandas, numpy or tabulate. | Remove `math`. The final list should be: `ipykernel`, `numpy`, `pandas`, `matplotlib`, `tabulate` (or drop tabulate, see X15), and `graphviz` only if OV keeps its diagram cell (see E8). Remove `pytest` unless tests are added (G16). | Ran |
| E2 | NB1 cell 6 (`zc.add_zero_rate(0.5, 0.0125)  # 6-month rate` is the first point); NB1 cell 3 (inline `exp_interp`); NB1 cells 14, 16, 18 outputs; `curve_classes_and_functions.py` `exp_interp` (`idx = np.searchsorted(xs, x) - 1`) | The demonstration curve has nodes at 0.5, 1, 2, 3, 4 and none at 0. Every instrument has a cash flow at time 0 (the price), and the bills and the quarterly bond have flows at 0.25. For a maturity below the first node `idx` becomes -1, so Python indexing wraps around and the function interpolates between the **last** node (4 years) and the **first** (0.5 years), then extends that line back. Result: `get_discount_factor(0)` = **1.018745** (correct: 1) and `get_discount_factor(0.25)` = **1.006180** (correct: 0.996880 with a flat 1.25% rate to the first node). Both are above 1 with all rates positive. Consequences in stored outputs: cell 14 `zc.npv(my_bank_bill)` prints `0.249012453953398` (correct 1.1658 = -98.5222 + 100 x 0.996880); cell 16 "The PV of the bond" prints `1.583902529149313` (correct 3.4584 = -100 + 2.5 x 0.993769 + 102.5 x 0.985112); `my_bond_2` is 11.1307 from the class (correct 31.1239; not actually printed, see E4). Only cell 12 (flows at 1 and 2.5 years, no time-0 flow) is right: 2373.2525. The correct values assume DF(0) = 1 and a flat 1.25% zero rate from 0 to 0.5 years; see "The NB1 portfolio NPV" for the sensitivity to that choice. | A discount factor above 1 for today's cash is nonsense, and the notebook's first valuations are all wrong while looking plausible. Students will copy this pattern into labs. | (a) Have `ZeroCurve.__init__` seed the curve with the node (0, DF = 1), as `YieldCurve.bootstrap` already does; or, as a minimum, add `zc.add_zero_rate(0, 0)` first in NB1 and say why. (b) In `exp_interp`, raise a clear `ValueError` when `x` is outside `[xs[0], xs[-1]]`, or apply an explicit, documented rule. (c) Re-run NB1 so the stored outputs change. See Decision 12. | Ran (both reviews; merge) |
| E3 | NB1 cell 18: `print("The PV of the portfolio is : " + str(zc.npv(my_portfolio)))`, stored output `-3199.380819599886`; `ZeroCurve.npv`; `CashFlows.get_cash_flow`; `Portfolio.set_cash_flows` | `Portfolio.set_cash_flows` appends every instrument's cash flows without netting, so dates repeat (time 0 appears four times). `npv` loops over `get_maturities()` and calls `get_cash_flow(maturity)`, which returns the amount at the **first** matching date every time. The four time-0 outflows are each valued as -1076.52, and so on. Minimal reproduction: `cf.add_cash_flow(1, 100); cf.add_cash_flow(1, 50)` on a curve with a 5% one-year rate gives `npv` = 190.2459 (= 200 x e^-0.05); correct is 142.6844 (= 150 x e^-0.05). For the NB1 portfolio: 13.911 with this bug alone fixed, **38.507** with E2 fixed as well (full table in "The NB1 portfolio NPV"). The same bug breaks the natural check on a bootstrapped curve: for the NB2 portfolio each instrument reprices to 0.0 individually, but `yc2.npv(yc_portfolio)` returns -8.561 instead of 0. | The headline number of the notebook is wrong by a factor of more than 80, with the wrong sign. Any portfolio valuation is wrong, since a portfolio always has repeated dates (at least time 0). | Iterate over pairs: `for maturity, amount in cash_flows.get_cash_flows(): npv += amount * self.get_discount_factor(maturity)`. Separately decide whether `Portfolio` should net flows by date (Decision 6). NPV is additive: add an assertion in the notebook, and a test, that `npv(portfolio)` equals the sum of `npv(instrument)`. | Ran (both reviews; merge) |
| E4 | NB1 cell 18: `print("The PV of my_bond_2 is : " + str(zc.npv(my_bond)))` | Values `my_bond` (the 1-year 5% bond), not `my_bond_2`. Stored output `1.583902529149313` is identical to cell 16's. The value for `my_bond_2` is 11.131 on the curve as it stands and 31.124 once E2 is fixed. | A wrong number under a specific label; an attentive student sees the same figure twice and cannot tell why. | `zc.npv(my_bond_2)`. | Ran (both reviews; merge) |
| E5 | NB1 cell 19: "The same method call (`zc.npv(object)`) produces correct results whether we're valuing a simple cash flow stream or a complex portfolio of bonds and bills." | False given E2 and E3. | Tells students to trust output that is wrong. | Fix E2 and E3, then keep the sentence and back it with a check (sum of parts). | Ran |
| E6 | `README.md` "Educational Notebooks", "Recommended Learning Path" | Seven links point to files that do not exist: `object_oriented_programming/0_beginners_intro_to_OOP.ipynb`, `object_oriented_programming/1_overview_of_FM_yield_curve_objects.ipynb`, `object_oriented_programming/2_OOP_Concepts_wrt_FM_yield_curve.ipynb`, `1_zero_curve_working.ipynb`, `2_instruments_working.ipynb`, `3_yield_curve_working.ipynb`, `tutorial/yield_curve_tutorial.ipynb`. The folders `object_oriented_programming/` and `tutorial/` do not exist. The README does **not** list the notebooks that do exist: `0_OOP_intro_financial_instruments.ipynb`, `1_adding_a_zero_curve.ipynb`, `2_curve_enhancement_bootstrap.ipynb`, `OVERVIEW_OF_CLASSES.ipynb`. Only the four `time_value_of_money/` links, the two `.py` links and `LICENSE` resolve. | The README is the map of the week and seven of eleven notebook links are dead. The learning path cannot be followed. | Rewrite the README to the FM_intro standard (P1). | Ran (path test) |
| E7 | OV cell 10: "This flow is demonstrated in the repository's Jupyter notebooks, particularly in `3_yield_curve_working.ipynb`." | The file does not exist; the content is now NB2. | Dead reference. | Point to `2_curve_enhancement_bootstrap.ipynb` (or its new name, X1). | Ran (path test) |
| E8 | OV cell 11: `from graphviz import Digraph` ... `dot.render(diagram_path_write, format="png", cleanup=True)` | Needs the `graphviz` Python package (not in requirements) **and** the Graphviz system binary (`dot`), which is not in a default Codespace and cannot be pip-installed. Fails with `ModuleNotFoundError`, then after `pip install graphviz` with `ExecutableNotFound: failed to execute PosixPath('dot')`. `apt-get install -y graphviz` also failed until `apt-get update` was run. | The only code cell in the notebook fails for every student. The effort to fix it (sudo, apt) is out of proportion to a six-node diagram. | Recommended: delete the code cell and embed a committed image (`assets/class_diagram.png`), or draw the six boxes with matplotlib, which is already needed. If graphviz is kept: add it to requirements and add a `.devcontainer/devcontainer.json` that installs the binary. See Decision 4. | Ran |
| E9 | OV cell 11: `diagram_path_write = "class_diagram"`; `.gitignore` | Running the cell writes `class_diagram.png` into the repository root. It is not gitignored, so it appears in the student's `git status` as an untracked file (confirmed after the run). | Clutters the student's working tree; invites an accidental commit. FM_intro adopted a gitignored `output/` folder for this. | Write to `output/` and gitignore it, or remove the cell (E8). | Ran |
| E10 | All four TVM notebooks, first code cell: `import matplotlib.pyplot as plt` (TVM1 cell 3, TVM2 cell 3, TVM3 cell 2, TVM4 cell 2) | matplotlib is not in `requirements.txt`. With a requirements-only install each notebook fails at its first code cell and then throws `NameError` in later cells (in TVM1 and TVM2 the parameters are defined in the same cell as the import, so **every** later cell fails). | Four of eight notebooks cannot run from the documented install. | Add `matplotlib` to requirements. Also split imports from parameter definitions so one failure does not cascade. | Ran |
| E11 | NB1 cells 6, 12, 14, 16: `zc_dataframe.set_index('Maturity', inplace=True)` and three similar | On pandas 3.1.2 each raises `Pandas4Warning: The inplace keyword in DataFrame.set_index is deprecated and will be removed in a future version (PDEP-8).` Students see four pink warning blocks that are not in the stored outputs; the code will break at pandas 4. | A deprecated idiom taught as the model; noise that makes students think they broke something. | `df = df.set_index("Maturity")`, or pass `index=` when building the DataFrame. | Ran |
| E12 | `instrument_classes.py` `Bond.set_cash_flows`: `for i in range(1, self.maturity*self.frequency):` (same line in NB0 cell 14) | A float maturity gives a float to `range`: `Bond(maturity=1.5, coupon=.05, frequency=2)` then `set_cash_flows()` raises `TypeError: 'float' object cannot be interpreted as an integer`. So does `maturity=1.0`. | An 18-month bond is exactly what a student needs to bootstrap a semi-annual curve past 1 year (see E13), and it cannot be created. Australian Government bonds pay semi-annually, so the realistic case is out of reach. | `n_periods = round(self.maturity * self.frequency)` with a check that it is whole; use it in both `set_ytm` and `set_cash_flows`. | Ran (both reviews; merge) |
| E13 | `curve_classes_and_functions.py` `YieldCurve.bootstrap`; NB2 cell 0 "**Key Requirement**: The portfolio must be structured so that each bond introduces only **one new maturity point**"; the only other warning is a code comment above `set_constituent_portfolio` | The requirement is stated but not enforced, and the failures are opaque or silent. **(a) Gaps.** Any coupon date beyond the current last node raises `IndexError` from inside `exp_interp`, for example `index 4 is out of bounds for axis 0 with size 4` for a 2-year semi-annual bond with no 1.5-year node. Also crashing: bills at 0.25 and 0.5 then a 2-year annual bond (coupon at 1.0); bills, a 1-year semi-annual bond, then a 3-year semi-annual bond; a 0.5-year bill then a 1-year quarterly bond. With E12, the net effect is that the class works for bills, plus a 1-year semi-annual bond, plus annual-coupon bonds at consecutive whole years. **(b) Order.** Bills added out of maturity order (0.5 then 0.25) give node list `[0, 0.5, 0.25, 1, 2]`; node values are right but interpolation is silently wrong: `DF(0.4)` = 0.976551 (correct 0.977552), `DF(0.75)` = 0.951128 (correct 0.951939). Bonds added out of order (2-year before 1-year) raise `IndexError`. NB1 cell 18 itself builds its portfolio in descending maturity order (2-year bond then 1-year bond; 0.5-year bill then 0.25-year bill), so the course's own example portfolio cannot be bootstrapped. **(c) Duplicates.** A bill and a bond with the same maturity create duplicate nodes (`[0, 0.25, 0.5, 1, 1]`) and the bond then fails to reprice (NPV 0.576). Calling `bootstrap()` twice appends a second copy of every node (`[0, 0.25, 0.5, 1, 2, 0, 0.25, 0.5, 1, 2]`). **(d)** A `YieldCurve` with no portfolio set fails with `AttributeError: 'list' object has no attribute 'get_bank_bills'` because `self.portfolio = []`. **(e)** A bond whose `set_cash_flows()` was never called gives `IndexError`; one where it was called twice crashes the bootstrap (see E17). | Students experimenting, which the week should encourage, hit errors that say nothing about the cause, or get wrong numbers with no error at all. | Minimum: sort instruments by maturity inside `bootstrap`; clear the curve at the start of `bootstrap`; reject duplicate maturities; raise `ValueError("coupon date 1.5 is beyond the curve...")` naming the uncovered coupon date; default `self.portfolio = None` with a clear message. Better: implement the general method as an extension exercise (when a bond has more than one cash flow beyond the last node, solve for the final discount factor with a root finder, with intermediate discount factors interpolated as a function of the unknown). See Decision 13. | Ran (both reviews; merge) |
| E14 | `exp_interp` and the `ZeroCurve` getters and `add_*` methods | `exp_interp` needs sorted `xs` and an in-range `x`; neither is enforced or stated in NB1. **Beyond the last node:** `get_discount_factor(5)` on the NB1 curve raises `IndexError: index 5 is out of bounds for axis 0 with size 5`. **Unsorted nodes:** a plain `ZeroCurve` with nodes added 2, 1, 3 returns `DF(1.5)` = 0.941765 (correct 0.946485, rates 4%, 3%, 5%) with no error; other orders raise `IndexError`. **Single node:** `nan` with a `RuntimeWarning` for a maturity below the node, `IndexError` above it. **Time 0:** `get_zero_rate(0)` without a node raises `ZeroDivisionError`; `add_discount_factor(0, 1)` raises `ZeroDivisionError`. **Return types are mixed:** exact nodes return Python `float`, interpolated values return `numpy.float64`, so NB2 could print `np.float64(...)` inside tuples under numpy 2. | Same as E13: natural experiments produce confusing failures or silently wrong values. | Keep nodes sorted on insert (or sort inside the getters). Decide and document one rule outside the node range: either raise a clear `ValueError`, or extrapolate with a flat forward from the last segment, which is consistent with the method. Guard maturity 0. Return `float(y)`. | Ran (both reviews; merge) |
| E15 | NB1 cell 5: "We start by importing the ZeroCurve Class from the curve_classes_and_funcitons python file in the same way that we would import from any 3rd party library." | The notebook does not import it; `ZeroCurve` and `exp_interp` are defined inline in cell 3, and cell 6 uses that inline copy. (Also a typo, "funcitons".) | The text contradicts the code two cells above. Two copies of the class (notebook and module) can drift. | Pick one: define inline in NB1 as a teaching step, then say "this class is also saved in `curve_classes_and_functions.py`, which NB2 imports". | Read only |
| E16 | NB0 cell 17: "Both have methods to calculate price from yield and vice versa." OV cells 3 and 4: "Setters and getters for all attributes" | `Bond` has no `set_price` (no yield solver), in the notebook or the module (`hasattr(Bond, "set_price")` is False). Only `Bank_bill` goes both ways. The OV statement is untrue for `Bond` (no `set_price`, no `get_frequency`); the NB0 versions of the classes have even fewer. | A wrong statement about the code in front of the student. | Either correct the sentences, or add `Bond.set_price` using a root finder. The second is a good exercise: yield from price has no closed form (see P3). | Ran (both reviews; merge) |
| E17 | NB0 cells 12, 16, 21, 27 and both `__init__` methods, for example `bill = Bank_bill(face_value=100, maturity=0.25, ytm=0.02)` then `bill.set_ytm(0.02)  # This calculates the price`; NB1 cell 4: "The class automatically maintains consistency between different representations" | An object's state can disagree with itself. **Constructors** accept `ytm` and `price` but do not reconcile them: `Bank_bill(face_value=100, maturity=.25, ytm=.02).get_price()` returns `100`, not 99.5025; `Bond(coupon=.05, ytm=.04).get_price()` returns `100`. So the yield has to be given twice. In cell 21 the bond is built with `ytm=0.04` and then repriced in the loop with `set_ytm(0.03)`; the printed price `$100.98` is the 3% price, with no comment. **Setters** `set_maturity`, `set_face_value`, `set_coupon`, `set_frequency` do not reprice: after `set_ytm(.05)` on a 0.25-year bill, `set_maturity(.5)` leaves the price at 98.7654, where 5% for half a year is 97.5610. **Cash flows:** `set_ytm` or `set_price` after `set_cash_flows` leaves the old price in the cash-flow list; `set_cash_flows()` called twice duplicates the flows (and then crashes the bootstrap). The NB1 cell 4 claim about automatic consistency is true of `ZeroCurve` only. | An object that can hold a yield and a price that disagree is the opposite of the encapsulation the notebook is teaching. | Price in `__init__` from `ytm` (or from `price`, one of the two); reprice in every setter; regenerate cash flows on demand (`get_cash_flows` builds them) instead of storing them through a separate call, or at least have `set_cash_flows` clear before filling. | Ran (both reviews; merge) |
| E18 | `Bond.set_ytm` (module and NB0 cell 14): `... / rate_per_period`; module default `ytm=0` | `set_ytm(0)` raises `ZeroDivisionError`, and 0 is the constructor's own default yield. At zero yield the price is simply the undiscounted sum (face plus n coupons). Negative yields work and match an independent sum (1-year 5% semi-annual at -1%: 106.0453 both ways). FM_intro's reviewed `bond_valuation` has a zero-rate guard (FM_intro finding P16). | Inconsistent with week 1; the default value is one that crashes the pricing method. | Price as an explicit sum over the cash flows (which also teaches more than the closed form and reuses `CashFlows`), or special-case `ytm == 0`. | Ran (both reviews; merge) |
| E19 | TVM3 cell 8: `fv1, fv2 = 1.04, 1.15`, `# Verify this matches the rate from discount factors`, `# Note: If fv1 = 1/df1 and fv2 = 1/df2, then r_fv ≈ r_implied` | The cell claims to verify that the future-value-factor rate matches the discount-factor rate, but 1.04 and 1.15 are not the reciprocals of 0.96 and 0.85 (1/0.96 = 1.041667, 1/0.85 = 1.176471). The output shows `5.03%` against `6.08%`: the "verification" visibly fails, and the stored output contradicts the text. Using 1.04 for 0.96 is the common confusion of a discount of 4% with an interest rate of 4%. With true reciprocals the rate is ln(1.176471/1.041667)/2 = 0.060848, **exactly** equal to the discount-factor rate, so the note's "≈" should be "=". The arithmetic 5.03% is right for the inputs given; the inputs are the problem. | A check that does not check; students conclude the two representations give different rates. | `fv1, fv2 = 1/df1, 1/df2`; print both rates and assert they are equal; change "≈" to "=". Worth a sentence on why 1/0.96 is not 1.04. | Ran (both reviews; merge) |
| E20 | NB1 cell 16: `print("The PV of the bond is : " + str(zc.npv(my_bond)))`; same wording in cell 18 ("PV of the portfolio") and heading cell 8 "Instrument Valuation" | The cash flows include the purchase price at time 0 (`(0, -99.99999999999999)`), so `npv` returns the value on this curve minus the price at the quoted yield: the NPV of buying at the market price, not the present value of the bond. The printed "PV" is 1.58 for a bond priced at 100; a student will read it as the bond's value. Nowhere is the number interpreted. The content review flagged the intended convention for specialist confirmation; the finance review confirmed that the label is wrong. | A mislabelled quantity; a student reading "PV of the bond is 1.58" for a par bond is rightly confused. | Label it "NPV of buying at market price (curve value minus price)" and print the curve value of the future flows separately, so there is a PV that can be compared with the price. Explain the sign: positive because the curve's rates (1.25% to 4.5%) are below the instrument's yield (5%); a non-zero NPV here means only that the curve and the quoted yield are inconsistent. | Ran (both reviews) |
| E21 | OV cell 10: "In this diagram "uses" means that one class is being used to create an object (instantiate) of the other class. For example, a Portfolio object is used to create a YieldCurve object"; cell 11 edges | A `Portfolio` is not used to instantiate a `YieldCurve`; it is passed to one that already exists (`set_constituent_portfolio`). The diagram also omits `Portfolio` inheriting from `CashFlows`, contradicting the tree in OV cell 1 and the code, and draws inheritance arrows from parent to child (the reverse of the usual convention). "the first 5 of these usage types" refers to steps, not types. | The one diagram of the design is inaccurate. | Redraw: inheritance (child to parent), "contains" (Portfolio has bills and bonds), "is built from" (YieldCurve from Portfolio), "values" (`ZeroCurve.npv` takes any `CashFlows`). | Read only (diagram rendered in Run B) |
| E22 | TVM3 cell 9: "**Term structure properties**: Produces smooth discount curves and forward rates", "No-arbitrage: Maintains mathematical consistency in forward rates", and "industry standard"; NB1 cell 2: "This ensures that rates interpolate smoothly and maintain the no-arbitrage property of continuously compounded rates"; OV cell 8: "ensuring smooth and theoretically sound rate transitions"; TVM2 cell 11: "Allows for smooth interpolation between rates" | Three overclaims about the interpolation method. **(a) Smoothness (false).** Log-linear interpolation of discount factors makes the continuously compounded forward rate **constant** between nodes and makes it **jump** at every node. The discount curve is continuous but kinked; the forward curve is a step function. This is the method's best-known weakness. In the NB2 curve the forwards are 6.85% (0.25 to 0.5), 7.88% (0.5 to 1), 10.48% (1 to 2); in the NB1 curve 1.75%, 3.5%, 5.5%, 7.5%. TVM3 cell 6 would show this if it plotted forwards as well as discount factors. **(b) "No-arbitrage property" (not a defined property).** Continuous compounding is a quoting convention. The true statement: with log-linear discount factors, forwards between nodes are non-negative if and only if node discount factors are non-increasing, and interpolated values are consistent across the discount-factor, AtMat and zero-rate views. **(c) "Industry standard" (imprecise).** Log-linear on discount factors is one common choice and a sensible default. Monotone convex and spline methods on zero or forward rates are equally standard, and are chosen because of the forward jumps in (a). | Overclaims that a later course, or an interviewer, will contradict. | Say what it is: "piecewise-constant forward rates; simple, local, and guarantees positive forwards whenever node discount factors are decreasing, at the cost of jumps in the forward curve at nodes". Plot the step-shaped forward curve (G8). | Read only for the text; forwards computed (finance review; merge) |
| E23 | NB2 cell 0 step 1: "Add a zero rate of 0% at time 0"; `YieldCurve.bootstrap` (`self.add_zero_rate(0,0)`) | What is needed at time 0 is DF(0) = 1. The zero rate at t = 0 is undefined (0/0), and its limit is the short rate, not zero. `yc.get_zero_rate(0)` returns 0 while `yc.get_zero_rate(0.01)` returns 4.969%, so any plot of zero rates from this object shows a false drop to 0% at the origin. This matters as soon as G10 (plot the curve) is acted on. | States that the time-0 rate is 0%, which is false, and builds it into the object. | Describe the step as "DF(0) = 1"; have `get_zero_rate(0)` return the first-segment rate or `None`. | Ran (finance review; merge) |

## G: Gaps

Judged against what the reviewed FM_intro teaches, and against what a week on yield curves needs. FM_intro has no classes, no `enumerate`, no `zip`, no `.index()`, no `super()`; it does teach functions, defaults, docstrings, modules, `importlib.reload`, pandas basics, basic matplotlib, f-strings and a bond-valuation function.

| ID | Where | Gap | Suggested fix | Checked |
|---|---|---|---|---|
| G1 | NB0 cells 2 to 4 | Classes are taught from nothing in one step: the first class (cell 3) is 28 lines with `__init__`, `self`, two attributes and five methods, and the explanation of `self` is one line ("`self` refers to the instance of the object being created or manipulated"). Not taught: what `self.x = ...` does; that `obj.method(a)` passes `obj` as `self`; reading an attribute with a dot; that students have already used objects and methods (`prices.append(...)`, `df.head()`), which is the natural bridge from FM_intro. | Start with a three-line class with one attribute, create two instances, show they hold different data, then add one method, then build up to `CashFlows`. Link to list and DataFrame methods from week 1. | Read only |
| G2 | NB0 cell 3 (`zip(self.maturities, self.amounts)`, `.index(maturity)`), cell 21 (`enumerate(instruments, 1)`, `type(instrument).__name__`), cell 25; TVM1 cells 3 and 5; TVM2 cell 10 | `zip`, `enumerate`, `list.index` and `type(x).__name__` are used without explanation and are not in FM_intro (searched). | One short "three tools we need" cell before first use, or avoid them in the first class. | Ran (search of FM_intro) |
| G3 | NB0 cells 10, 14, 25; NB2 cell 0 | `super().__init__()` is used with a one-line gloss. What happens if it is omitted is not shown. | Show the `AttributeError` when `super().__init__()` is left out (labelled as a deliberate error, as FM_intro does). | Read only |
| G4 | NB1 cell 18 output: `[<instrument_classes.Bond object at 0x7799307b0fb0>, ...]` | Printing objects gives memory addresses; `__repr__`/`__str__` are never taught, so the notebook prints something unreadable and moves on. | Teach `__repr__` in NB0 (five lines) and add it to the module classes. Also mention `isinstance`. | Read only |
| G5 | README "Method Overriding: Customizing behavior in child classes"; NB0 | Overriding is listed as covered but never shown: `set_cash_flows` exists only in the children, so nothing is overridden except `__init__`. Abstract or base methods are not discussed. | Give `CashFlows` (or a new `Instrument` base class) a `set_cash_flows` that raises `NotImplementedError`, then override it. | Read only |
| G6 | NB0 cell 10 (`self.price = self.face_value / (1 + ytm * self.maturity)`, "Simple interest formula for bank bills"); TVM1 to TVM4 | Simple interest is never taught, yet the first instrument priced (the bank bill) uses it. The TVM notebooks cover compound and continuous rates only. Yield to maturity is used from NB0 cell 10 onward and never defined. | Add simple interest and the bank-bill formula, with the actual/365 day count (G12), to TVM1; define YTM where first used. | Read only (both reviews) |
| G7 | NB0 cell 14 ("Standard bond pricing formula", annuity factor) | The bond price formula appears with no derivation and no link to the cash flows it summarises. FM_intro notebook 6 has a bond valuation function, which is not referenced. No check that the formula price equals the sum of discounted cash flows. (It does, for every case the finance review tried, including negative yields.) | Reference FM_intro's function; price by discounting the cash-flow list and show it equals the closed form. | Read only; equality ran (finance review) |
| G8 | Whole repository | **Forward rates are never defined or computed**, although the whole interpolation scheme is a statement about forwards; TVM2's example (5% for two years then 8% for three) is exactly a forward-rate calculation; TVM2 cell 11 claims the averaging property "simplifies extraction of implied forward rates"; TVM4 cell 11 names "forward rate agreements" as an application; and the deleted tutorial and the labs (forward-starting bill) rely on them. | Add a forward-rate section to TVM2 (see P15). Define `f(T1,T2) = ln(DF(T1)/DF(T2))/(T2-T1)`, add `ZeroCurve.get_forward_rate(t1, t2)` (as an exercise), and plot the step-shaped forward curve next to the zero curve (E22). | Read only (both reviews) |
| G9 | Whole repository | Terms used but never defined: zero rate / zero-coupon rate (first used NB1 cell 0), discount factor (first used TVM3 cell 1, defined later in TVM4 cell 3), term structure, par, coupon frequency, bootstrapping (defined only as an algorithm), "AtMat". The difference between a yield-to-maturity curve, a par curve and a zero curve is never explained, yet the class that holds zero rates is called `YieldCurve` (see P18 and G19). | A glossary in the README (FM_intro standard) and a definition at first use. | Read only |
| G10 | Whole repository | A week on yield curves that **never plots one**. NB1 and NB2 print lists of discount factors; the zero rates from the bootstrap are never shown. They are 4.969%, 5.912%, 6.895%, 8.688% (continuous) at 0.25, 0.5, 1 and 2 years for the NB2 example; both reviewers had to compute them. | In NB1 and NB2 plot zero rate against maturity, and discount factor against maturity, using the `get_` methods on a grid. This also shows interpolation at work. Fix E23 first, or the plot drops to 0% at the origin. | Ran (computed by both reviews; merge) |
| G11 | Whole repository | No real market data and no Australian context: no BBSW, no Australian Government bonds (semi-annual coupons), no RBA or AOFM data, no explanation of what shapes a curve. All rates are invented and some are odd (bills at 6% and 7% valued on a 1.25% curve; a curve rising 370 basis points between 3 months and 2 years in NB2). | Use a committed CSV of illustrative or real ACGB/BBSW yields (labelled as such, with the date), per the FM_intro standard for data with a fallback. See Decision 9. | Read only |
| G12 | NB0 cell 9 and `Bank_bill` (`maturity=0.25`); NB0 cell 14 and `Bond.set_ytm` ("Standard bond pricing formula"); whole repository | Time is a bare float in years, and the simplifications this implies are never stated. **Bills.** `price = face/(1 + ytm*maturity)` is the right form (simple interest on a yield basis, the Australian convention, unlike US bills quoted on a discount basis). The market formula is `P = F/(1 + y*d/365)` with `d` in days. A 90-day bill is 90/365 = 0.24658 years, not 0.25 (which is 91.25 days). At 5% on $1m face: $987,821.38 (90 days, actual/365) against $987,654.32 (0.25 years), a $167 difference. **Bonds.** The annuity formula is valid only on a coupon date: it assumes a whole number of periods to maturity and the next coupon exactly one period away. There is no accrued interest, no clean/dirty distinction, no settlement and no ex-interest period. The notebook does not claim this is the Australian Government bond formula, and it is not: that formula is `P = v^(f/d) * (c + g*a_n + 100*v^n)` per $100 face, semi-annual; on a coupon date it reduces to the class formula. **Risk measures.** Duration and DV01 are never defined, though TVM2 cell 11 names duration and the README mentions a hedging lab, which presumes DV01. Convention statements here were checked against a source where possible; see "Australian market conventions: what was confirmed" (the 7-day ex-interest period and 3-decimal rounding are not confirmed against a source). | One "simplifications we are making" box in NB0 and the README. Either let `Bank_bill` take days and compute `maturity = days/365`, or say in NB0 cell 9 that 0.25 is a simplification and give the market formula. For bonds, either one short section each on accrued interest, clean versus dirty price and duration/DV01, or an explicit statement that they are out of scope for the week and where they are covered. See Decision 14. | Read only; bill figures ran (finance review; merge) |
| G13 | NB1 cell 9: "Take a look at the `instrument_classes.py` file which now serves as this library." | How a class gets from a notebook into a `.py` file is not shown (FM_intro notebook 6 section 11 does this for functions with `finance_tools.py`; not referenced). Why `importlib.reload` is needed is in a bullet in cell 0 only. The glossary terms module/library/package are used loosely ("this library", "3rd party library"). | Reference FM_intro notebook 6; use "module" for the `.py` file; one sentence on `reload`. | Read only |
| G14 | `ZeroCurve.get_*`, `CashFlows.get_cash_flow`: `if maturity in self.maturities:` | Lookups rely on exact float equality. FM_intro (finding G2) explicitly teaches the float-equality caution; this code ignores it. `0.1*3 == 0.3` is False, so a cash flow added at `0.1*3` cannot be found at `0.3` (`get_cash_flow` returns `None`, and `npv` would then raise `TypeError`). It works in the notebooks only because `i/frequency` happens to be exact for 2 and 4. | Say so and why it is safe here, or round maturities, or use `math.isclose`. Make it a discussion point. | Ran |
| G15 | NB0 cell 7 ("it protects the internal data and provides a controlled interface") against cells 12, 16 (`bill.face_value`, `bond.frequency`) and NB1 cell 16 (`my_bond.coupon`, `my_bond.ytm` ...) | The notebook says data is accessed through methods and then reads attributes directly throughout. Python's actual convention (public attributes, `_private` by convention, `@property` when logic is needed) is not taught. | Teach the Python convention honestly; see P10. | Read only |
| G16 | `requirements.txt` (`pytest`), repository | pytest is installed but there are no tests, and testing is never mentioned. The bugs in E2 to E4 are the kind a three-line test catches. | Either add a small `tests/` folder and a short "how do we know the class is right?" section (a strong addition for this week), or remove pytest. See Decision 10. | Ran |
| G17 | NB2; whole repository | Nothing is done with the finished curve, and the bootstrap is never checked. NB2 prints discount factors but never shows that `yc2.npv(instrument)` is 0 for each input, which is the definition of a correct bootstrap. (It is: all four instruments return exactly 0.0. The portfolio-level check returns -8.561 only because of E3.) There is no pricing of an instrument that was not in the bootstrap, no forward rate, no "what if rates rise 1%". The week ends at a printed tuple (NB2 cell 4). | Add a closing section in NB2 that reprices the inputs to show NPV = 0, prints the zero rates as well as the discount factors (G10), prices a new bond, and computes a forward. | Ran (both reviews; merge) |
| G18 | `Bank_bill.ytm`, `Bond.ytm`, `ZeroCurve.zero_rates`; OV cell 3 ("annualized return"); NB1 cell 0 ("Zero Rates: Interest rates for zero-coupon bonds"); NB1 cell 6 comment ("These rates represent annual interest rates for zero-coupon bonds") | Three different rate conventions share the names "rate", "ytm" and "yield" with no statement of basis. Bill `ytm` is simple interest. Bond `ytm` is compounded at the coupon frequency. Curve `zero_rate` is continuously compounded. Example from NB2: the 0.25-year bill is input at 5.00% and the bootstrapped zero rate at 0.25 years is 4.969%. Both are right; nothing tells the student why they differ. (The mixing is internally sound: the discount factor from a bill, `price/face`, does not depend on the yield convention.) | One table of conventions and a conversion cell: `z = ln(1 + y*T)/T` for a bill, `z = m*ln(1 + y/m)` for an m-compounded rate. State the compounding basis wherever a rate is introduced. See also G20. | Read only; figures ran (finance review; merge) |
| G19 | Whole repository | **Par yields** are never mentioned, and with them the par / zero / forward distinction, which is what a yield-curve week is for. From the NB2 curve: 1-year semi-annual par yield 6.998%, 2-year annual par yield 8.992%, against continuous zero rates of 6.895% and 8.688%. | Add a short section defining the three curves and compute the par yields from the bootstrapped curve. | Ran (finance review; merge) |
| G20 | TVM1 cell 7 | Conversion functions cover discrete to EAR, continuous to EAR and annual to continuous only. The general conversion students need next (semi-annual bond yield to continuous, and back) is missing, as is conversion between two discrete frequencies. The functions have no docstrings although FM_intro teaches them. | Add `discrete_to_continuous(rate, n)` implementing `r_c = m*ln(1 + r_m/m)` and its inverse, plus conversion between two discrete frequencies, with docstrings; use them on a bond yield. | Read only (both reviews) |

## S: Sequencing and structure

| ID | Where | Issue | Suggested fix | Checked |
|---|---|---|---|---|
| S1 | Repository layout | There is no usable order. Root notebooks are numbered 0 to 2; the TVM folder has its own 1 to 4; OV is unnumbered. The README's path (OOP intro, then TVM, then overview, then working notebooks, then tutorial) refers mostly to deleted files. | One numbered sequence stated in the README, for example: TVM 1 to 4, then NB0, NB1, NB2, with OV as a reference page. See Decision 2. | Read only |
| S2 | TVM folder against NB0 and NB1 | NB1 depends on continuous compounding, AtMat factors and exponential interpolation (TVM1, 3, 4) from its first cell, and NB0 depends on simple interest (taught nowhere, G6) and the bond formula. So the TVM notebooks are prerequisites, not a side folder, but nothing says so and no root notebook links to them. | State the dependency; link from NB0 and NB1 to the TVM notebooks. | Read only |
| S3 | TVM3 before TVM4 | TVM3 interpolates discount factors and "future value (at-maturity) factors" (cells 1, 3, 7); these are first defined in TVM4 cell 3 ("**Discount factor**: Present value of 1 unit of currency at a future date"). | Move the definitions (TVM4 cells 3 to 6) ahead of interpolation: either swap the notebooks or merge them. | Read only |
| S4 | TVM3 cell 7 and TVM4 cells 7 to 8; TVM1 cell 9 | Heavy overlap. The interpolation formula for both factor types appears in TVM3 and again in TVM4. TVM1 cell 9 ("Key Properties of Continuously Compounded Rates") summarises TVM2 and TVM3 before they are taught. Four notebooks hold about 35 minutes of material. | Merge into two notebooks: (1) compounding conventions, simple interest, conversions, discount and accumulation factors; (2) time-weighted averages, forward rates, interpolation. | Read only |
| S5 | NB0 cells 3, 10, 14, 25 against `instrument_classes.py`; NB1 cell 9 "In the previous notebook, we created a series of financial instrument classes ... `instrument_classes.py` file which now serves as this library" | The classes students build in NB0 are **not** the ones in the module. Differences: NB0 `Bank_bill` has no `set_face_value`, `set_maturity`, `get_face_value`, `get_maturity` (the last two are called by `bootstrap`); NB0 `Bond` defaults are `coupon=0.05, ytm=0.05` against the module's `coupon=0, ytm=0`, and it lacks the four setters NB1 cell 16 uses (`my_bond.set_maturity(1)` and so on); NB0 `Portfolio` has `total_value()` and `list_instruments()` and its `add_*` methods return strings, none of which is in the module. The NB0 versions have docstrings; the module versions have none. | Make the module the exact end state of NB0 (ideally NB0 ends by writing or showing the module), and keep one version. | Read only (compared by reading) |
| S6 | NB1 cell 3 and `curve_classes_and_functions.py` | `ZeroCurve` and `exp_interp` exist twice (inline in NB1 with docstrings, and in the module without). NB1 uses the inline copy, NB2 the module. They are currently identical in behaviour but will drift. | As S5 and E15. | Read only |
| S7 | NB0 cells 23, 24, 29 | "Key OOP Concepts Demonstrated" (a full review, cell 23) comes before the Portfolio section (cells 24 to 28), then a second summary follows (cell 29). Composition is introduced after the review that lists the "key concepts". | Move Portfolio before the review, and merge the two summaries into one "Recap and Next". | Read only |
| S8 | NB2 | One 60-line markdown cell (cell 0) holds all the theory, followed by one code cell (cell 4) that does everything: two bills, a first curve, two bonds, a second curve, seven unlabelled `print` calls. | Interleave: bills, print discount factors, check by hand; add the first bond, show the equation with numbers, solve; then the loop. One idea per cell. | Read only |
| S9 | OV | Placement unclear: unnumbered, capitalised, not in the README. It is a reference summary of all six classes, useful after NB2 or as a map before NB0. | Decide (Decision 2): make it the README's "map of the code" section or a clearly labelled reference notebook, and fix E7, E8, E21. | Read only |

## P: Pedagogy

| ID | Where | Issue | Suggested fix | Checked |
|---|---|---|---|---|
| P1 | `README.md` | Not to the FM_intro standard. No "who this is for" or prerequisites (FM_intro notebooks needed), no Codespaces instructions (it says clone, `pip install`, `jupyter notebook`; jupyter is not in requirements), no times, no accurate map, no glossary. The title "An OOP Teaching Repository" and the objectives make OOP the subject, with the yield curve as vehicle; the repository name says the reverse. Lists "simple animal examples", which were removed. | Rewrite: what the week is, prerequisites, Codespaces getting started, ordered map with times, glossary, where the labs live (`FM_labs`). | Read only |
| P2 | All eight notebooks | No learning objectives at the top of any notebook (NB1 has an "Overview" and "Key Concepts"; NB2 an "Overview"; none says what the student will be able to do). No "Recap and Next" at the end of any notebook. NB1 ends on the polymorphism box; NB2 ends on a code cell; the TVM notebooks end on bullet lists. | Add both to every notebook, as in FM_intro. | Read only |
| P3 | All eight notebooks | **No exercises at all.** No "Your turn", no predict-the-output prompts, no solutions. The only tutorial was moved out. A student can read the whole week without writing a line of code. | Add two or three predict prompts and a graded "Your turn" with collapsed, executed solutions per notebook. Candidates: add `__repr__`; add a `ZeroCouponBond` class; write `Bond.set_price` by bisection; add `get_forward_rate`; build a bill from a price; bootstrap a curve from a given table and plot it; break the "one new maturity" rule and explain the error; compute a par yield. See Decision 3 on the relationship to `FM_labs`. | Read only |
| P4 | NB0 cells 1 to 23 | Nine terms (class, object/instance, attribute, method, encapsulation, abstraction, inheritance, polymorphism, composition) in one notebook, several introduced in passing inside a long bullet (cell 17 introduces polymorphism and abstraction "As we discuss below" before their sections). For students with one week of Python this is too dense to retain without practice. | Split NB0 into two sittings (classes and objects; then inheritance, polymorphism, composition), each with exercises. Introduce each term once, at the point it is demonstrated. | Read only |
| P5 | NB0 cell 1 | Motivation is asserted ("The point of OOP is to build software in a way that reflects the real world") and not shown. Students have just learned functions; the notebook never shows the problem classes solve. | Open with the function-and-dictionary version of a bill in FM_intro style, show it getting unwieldy with two instruments, then introduce the class. | Read only |
| P6 | NB0 cells 24 to 28 | `Portfolio` is presented as composition but is declared `class Portfolio(CashFlows)` (inheritance) with no comment on the is-a/has-a difference. It keeps `self.bonds` and `self.bank_bills` in separate lists with separate `add_` methods and duplicated loops, which undoes the polymorphism lesson of cell 21 (one list of instruments, same calls). `add_bond` returns a status string (`return f"Bond added (maturity: {bond.maturity} years)"`), an odd habit to model. | One `add_instrument` and one list; explain why Portfolio both is a CashFlows and has instruments; no return strings. (The bootstrap needs bills and bonds separately; it can filter with `isinstance`, which is itself worth teaching.) | Read only |
| P7 | NB0 cell 28: "Aggregated Portfolio Cash Flows" | The output lists four separate lines at time 0 and several at 0.25, 0.5 and 1.0; nothing is aggregated. This is the same design issue that causes E3. | Net by date (dictionary keyed on maturity) and show the before and after. See Decision 6. | Ran |
| P8 | NB1 cell 6 | One cell creates the curve, adds five rates, prints nine values with little context, converts to numpy, builds a DataFrame, prints it and displays it again (the table appears twice in the output). The stated list of four things to explore (cell 5) is all in this one cell. The comment "These rates represent annual interest rates for zero-coupon bonds" does not say they are continuously compounded, which the class assumes (G18). | Split into four cells matching the list; show the zero rates as well as discount factors in the table; plot; state the compounding convention. | Read only |
| P9 | NB1 cells 14, 16, 18 | Results are printed without labels or interpretation: cell 14 prints `0.249012453953398`; cell 16 ends with an unexplained two-line `test_price = (my_bond.coupon/my_bond.frequency*...)` formula and prints `99.99999999999999`. Nothing says what a positive NPV means here or why the instruments' yields (5% to 7%) are unrelated to the curve (1.25% to 4.5%). Bond face values mix 100 and 1000. | Use instruments whose yields are consistent with the curve, or state the story ("you can buy at 6% what the curve values at 1.25%"). Label every output with an f-string; replace `test_price` with a named check and one sentence. | Read only |
| P10 | `instrument_classes.py`, NB0 | Java-style getters and setters for every attribute (`get_price`, `set_face_value`, ...) are presented as what encapsulation means. This is not idiomatic Python and it doubles the size of each class. | Public attributes for plain data, `@property` where a calculation is involved (price from yield), methods for actions. If properties are judged too advanced, keep plain attributes and a `price_from_ytm()` method, and say that Python does not enforce privacy. Decision 5. | Read only |
| P11 | NB1 cells 4, 7, 19; NB2 cell 0 | The "OOP Concept" boxes are long and promotional in tone ("beautifully illustrates", "powerful demonstration", "the clever part", "both powerful and elegant!", "builds knowledge at each step!"), with a generic car analogy and four-item benefit lists. They restate NB0 and add little. | Cut each to two or three sentences tied to the code just run. Plain register, as adopted in FM_intro (P5 there). | Read only |
| P12 | NB2 cell 4 | Output is five raw tuples and lists. The bootstrap equation in cell 0 is never worked with the example's numbers. No zero rates, no table, no plot, no check that the curve reprices the bonds (G17). A first `yc` is built from bills only and then abandoned without comment; commented-out code (`# print(yc_portfolio.get_cash_flows())`) and two leading blank lines remain. | Work the 1-year bond by hand in markdown (3 x 0.97087 known, solve for DF(1) = 0.93337), then show the code doing the same; table and plot; reprice. | Ran (numbers) |
| P13 | NB0 cells 14 and 16, module defaults (`frequency=4`) | Bond examples are mostly quarterly-coupon bonds ("5% annual coupon, paid quarterly"), the module default. A default of `frequency=4` is unusual: Australian Government bonds and most fixed-rate bonds pay semi-annually (confirmed for Australian Government bonds; see the conventions section). NB2 uses a semi-annual and an annual bond. | Default to semi-annual; use ACGB-like examples. | Read only (both reviews) |
| P14 | TVM1 to TVM4 | Thin: mostly formula, one code cell, one sentence. No objectives, no exercises, no worked interpretation of results, no finance context for why a market practitioner needs continuous rates (they are used because the curve class stores them; say so). TVM4 cell 8 demonstrates interpolation on a flat 6% curve, where any method gives the same answer. | Enrich when merging (S4): bank example for compounding (term deposit paying quarterly against monthly), non-flat interpolation example, exercises. | Read only |
| P15 | TVM1 cell 9 item 2; TVM2 cells 1, 2, 9: "A continuously compounded rate for a combined period is the time-weighted average of the individual rates" | The algebra is right and all numbers were confirmed, but the claim is true only for rates applying to back-to-back periods, and the notebook never says so. A student who has just met zero rates will average the 2-year and 3-year zero rates. The two rates in the example are not named as what they are: a 2-year zero rate and a 2-to-5-year forward rate, giving a 5-year zero rate of 6.8%. The relation that matters for the curve is `z(T2)*T2 = z(T1)*T1 + f(T1,T2)*(T2-T1)`: the zero rate is the time-weighted average of the forwards, and equivalently `f = (z2*T2 - z1*T1)/(T2-T1)`. The contrast is also missing: the property does **not** hold for discretely compounded rates, which combine geometrically. Without the counter-example the "key advantage" has no force. | Name r1 as the 0-to-t1 zero rate and r2 as the forward rate from t1 to t1+t2; add the forward-rate extraction as a worked cell (G8); add the annual-compounding counter-example. | Read only; numbers ran (finance review) |
| P16 | TVM1 cell 3: `frequencies = [1, 2, 4, 12, 365, 'continuous']` with `if n == 'continuous':`; `print(f"\033[4m...\033[0m")` | A list mixing integers and a string sentinel, a parallel `labels` list indexed with `enumerate`, and raw ANSI escape codes for underlining are poor models for beginners (and FM_intro teaches dictionaries, which fit here). The output label "Annual yield" in cell 3 is what cell 6 then names the "effective annual rate (EAR)". | Dictionary of label to frequency, handle continuous separately, plain heading, one term (EAR). | Read only (both reviews) |
| P17 | Both modules and all notebooks | As a model of code quality: no module or class docstrings in the `.py` files; only `exp_interp` has one. Local variable `npv` inside method `npv`. `set_cash_flows` is a "set" that takes no value and appends. `get_zero_curve` returns maturities and **discount factors**, not zero rates. String building with `"..." + str(x)` (NB1 cells 16, 18) where FM_intro teaches f-strings. `YieldCurve.portfolio` is initialised to a list but expected to be a `Portfolio`. | Clean the modules to the standard FM_intro sets for functions; rename `set_cash_flows` to `build_cash_flows` (or generate on demand); rename `get_zero_curve` or return rates. | Read only |
| P18 | NB1, NB2, class names; NB2 cell 0 and cell 4 | **Naming.** `YieldCurve(ZeroCurve)` is named to demonstrate inheritance, but the name misleads. In market usage a "yield curve" is a curve of yields to maturity or par yields; what `bootstrap` produces is a zero curve, and what distinguishes the object is that it is bootstrapped from instruments. The distinction between par, zero and forward curves is what this week should teach (G19), and the naming blurs it. "A YieldCurve 'is a' ZeroCurve (with extra capabilities)" (NB2 cell 0) reads oddly to anyone who knows the terms. NB2's title and file name ("curve enhancement") do not say what it teaches. **Mixed instruments.** The example bootstraps bank bills and bonds into one curve. Bank bills carry bank credit; Commonwealth bonds do not. In practice bills go with swaps, and Treasury Notes with government bonds (this statement of practice is not confirmed against a source). Acceptable as a teaching simplification only if said out loud. | Rename to `BootstrappedCurve` (or keep and explain the naming); rename NB2 to `2_bootstrapping_a_zero_curve.ipynb`; add one sentence stating the bills-plus-bonds simplification. Decision 5 (renames affect `FM_labs`). | Read only (both reviews) |
| P19 | Stored outputs, all notebooks | Outputs are committed (good) but were not produced by a fresh top-to-bottom run: NB1 execution counts start at 9, NB2 at 3, TVM2 at 2, OV's only cell is 11. Kernel metadata says Python 3.12.1. | After the rewrite, execute each notebook in place from a fresh kernel, as done for FM_intro. | Ran (inspected metadata) |
| P20 | TVM3 cells 1 and 3 ("Implied continuous rate"; "constant continuously compounded rate between known points"); `exp_interp` docstring; TVM4 cell 5; OV cell 8 | Imprecise description of what the interpolation holds constant. It is the continuously compounded **forward** rate between the two nodes. TVM4 cell 5 writes `DF(t) = e^{-r t}` with a single `r`; the zero rate depends on `t`, so write `r(t)`. OV cell 8 says `exp_interp` "interpolates rates"; it interpolates factors. The resulting zero rate is linear in `r*t`, not in `r`: NB1 prints 3.10% at 2.5 years where linear interpolation of the rates gives 3.00%. That is correct for the method and worth a sentence so students are not surprised. | Say "constant forward rate between nodes"; write `r(t)`; correct the OV description; add the 3.10% against 3.00% remark in NB1. | Read only; figures ran (finance review) |
| P21 | NB2 cell 0: "zero rates aren't directly observable in the market" | Imprecise. Bank bills are zero-coupon, so their yields are directly observed zero rates (on a simple basis), as step 2 of the same cell says. | "Beyond the short end, zero rates are not directly observable." | Read only |
| P22 | TVM2 cell 11 ("Duration calculations - Helps in measuring interest rate sensitivity"); TVM4 cell 11 (forward rate agreements listed under at-maturity factors) | Application lists that do not follow from the content. Time-weighted averaging of rates has no direct role in duration, which is never defined. The forward rate agreement entry has no explanation. | Either show the link (the forward accumulation factor is AtMat(T2)/AtMat(T1)) or drop the entries. | Read only |

## X: Polish

All read only unless stated.

| ID | Where | Issue | Checked |
|---|---|---|---|
| X1 | File names | Inconsistent: `0_OOP_intro_financial_instruments`, `1_adding_a_zero_curve`, `2_curve_enhancement_bootstrap`, `OVERVIEW_OF_CLASSES` (capitals, unnumbered), `4_discount_vs_atmat`, module `curve_classes_and_functions.py` (a name that describes a file's contents by type). Suggest lower-case descriptive names and `curves.py` / `instruments.py` (Decision 5). | Read only |
| X2 | `instrument_classes.py`, all notebooks | `Bank_bill` breaks PEP 8 class naming (CapWords): should be `BankBill`. NB0 cell 17 extends the pattern: "say Bond_Corporate". | Read only |
| X3 | `curve_classes_and_functions.py`, NB1, OV, TVM3, TVM4 | `AtMats`, `get_AtMat` break PEP 8 (snake_case for attributes and methods). "AtMat" / "at-maturity factor" is house jargon; the standard terms are accumulation factor, capitalisation factor or future value factor (OV cell 6 already says "Accumulation factors"). Say so once. Three names are used for one thing: "Amount at Maturity (AtMat)" (NB1), "At-Maturity Factors" (TVM4), "future value factors" (TVM3). | Read only (both reviews) |
| X4 | NB1 cell 10 `import instrument_classes as instruments`; NB2 cell 2 `import curve_classes_and_functions as yCurve`, `import instrument_classes as inst`; NB1 cell 1 `import tabulate as tb`; NB1 cell 6 `zcT` | Aliases differ between notebooks for the same module; `yCurve` and `zcT` are camelCase. In NB0 cell 21 the list is called `instruments`, the same name NB1 uses for the module. | Read only |
| X5 | `instrument_classes.py` line 8: `# add a cash flow to the cash flow list you good thing`; `curve_classes_and_functions.py` line 9: `# random comment from howesrichard-tester`; line 8 `# make some imports` | Joke and test comments left in teaching code. | Read only |
| X6 | `instrument_classes.py` line 28: `# create a class for a bond that inherits from CashFlows` above `class Bank_bill` | Copy-pasted comment on the wrong class. First line `# cash_flows class`. `curve_classes_and_functions.py` lines 1 to 5: the header comment describes only `ZeroCurve` and two of its methods ("the class will have the following methods"), written as a prompt, not as documentation. Lines 95 to 97: "where all each successive bond". | Read only |
| X7 | `instrument_classes.py` `Portfolio.set_cash_flows`: `self.add_cash_flow(cash_flow[0], + cash_flow[1])` | Stray unary plus (twice). Line 95 is 148 characters. 31 blank lines with trailing whitespace; classes separated by one blank line (PEP 8: two). | Ran (pycodestyle) |
| X8 | NB2 cell 2 | `import pandas as pd` and `import math` are unused. NB1 cell 1 imports `math` and `numpy` for the inline class only. | Read only |
| X9 | NB1 cells 14 and 16: `# create a new dataframe called cash_flows_df to store the cash flows` | Comment copied from cell 12; the frames are `bill_cash_flows_df` and `bond_cash_flows_df`. Column names are `'maturity'`/`'amount'` in cell 12 and `'Maturity'`/`'Amount'` in cells 14 to 18. | Read only |
| X10 | Typos | NB0 cell 17: "characteristcs", "specialse". NB1 cell 0: "enable us" (enables), "calcualations"; cell 5: "funcitons"; cell 9: "this instruments"; cell 11 heading: "containing to cashflows" (two); cell 17: "a a new one". OV cell 10: "diagramatically". | Read only |
| X11 | All files | Spelling mixes American and Australian within single cells: "Specialized", "behaviors", "organize", "Visualizing", "modeling", "enrollment" alongside "standardised", "specialised", "behaviours" (NB0 cells 1, 7, 17). The course is Australian (`FM_portfolio_optimisation`); pick Australian spelling. "cashflow(s)" and "cash flow(s)" are both used throughout. | Read only |
| X12 | NB1 | Heading levels: four level-1 headings in one notebook (cells 0, 2, 5, 8), then level-3 headings (cells 9 to 17) with no level 2. NB0 uses level 2 throughout and level 3 for two classes only. TVM1: title and first heading repeat ("# Time Value of Money: Introduction to Compounding Frequency" / "## 1. Introduction to Compounding Frequency"), and "1." is the only numbered section. | Read only |
| X13 | NB1 cell 0 "Dependencies": "The notebook uses standard Python libraries ... numpy ... pandas ... tabulate" | numpy, pandas and tabulate are not standard-library; under the FM_intro glossary they are libraries that must be installed. | Read only |
| X14 | NB0 outputs (cells 6, 16, 28): `Time 0: $-100`, `$-101.91` | Negative amounts print as `$-100`; use `-$100.00`. Cell 6 prints `$5` and `$105` without decimals while later cells use two. | Read only |
| X15 | NB1 cell 16 | `tabulate` is imported for one print of a three-row table that pandas already displays. An extra dependency for no teaching gain; drop it or justify it. | Read only |
| X16 | `pyproject.toml` | `requires-python = ">=3.8"` against README "Python 3.7+" (both stale; Codespaces is 3.14). Placeholder comment `# Add other dependencies`. Lists `pandas` as a dependency though neither module imports it. Description "Financial Markets Yield Curve Analysis Tools"; author `{name = "Richard"}`. Its purpose (commit `2b9e66c`, "enable pip install from other repos") is not documented in the README. | Read only; `pip install -e .` ran |
| X17 | `.gitignore` | Missing `.venv/`, `*.egg-info/` (created by `pip install -e .`), `.env`, `output/`, `class_diagram.png`. Has both `*.pyc`/`*.pyo`/`*.pyd` and `*.py[cod]` (duplicate). | Ran (untracked files observed) |
| X18 | All notebooks | Single-quoted strings are common (`'continuous'`, `'Maturity'`, `'keys'`, `'b-'`); FM_intro standardised on double quotes. | Read only |
| X19 | README | "Contributing ... open an issue or submit a pull request" and "Created by howesrichard for teaching object-oriented programming to finance students" are generic open-source boilerplate, not course information. The "Financial Engineering" heading for bill and bond pricing overstates. The README uses `pip` and `jupyter notebook`; the FM_intro standard is `python3` and Codespaces. | Read only |
| X20 | OV cell 0 and README | "Financial Modeling Yield Curve Objects", "FM_yield_curve repository" repeated in most cells; OV cell 10 "pricing, risk analysis, or forecasting" (the curve does no forecasting). OV cell 8 says `exp_interp` interpolates "rates"; it interpolates factors (see P20). | Read only |
| X21 | NB2 cell 4 | Variables `bond` and `bond2`, `bank_bill_1` and `bank_bill_2`, `yc` and `yc2`: inconsistent numbering. `yc=yCurve.YieldCurve()` without spaces around `=`; `.25`, `.5`, `.05` without leading zeros (NB1 cell 18 `set_maturity(.5)` too). | Read only |
| X22 | TVM2 cells 4 and 5; TVM2 cell 11; TVM4 cell 11 | Two different ways of building a multi-line string in adjacent cells (implicit concatenation, then `+`). TVM2 cell 11 lists "Duration calculations" as an application with no explanation (the substance is in P22). TVM4 cell 11 "personal preference". | Read only |

---

## Verified correct

From the finance review: recomputed independently and confirmed to the printed precision. Items marked (merge) were recomputed a second time during the merge check.

- TVM1 cell 2: `FV = PV(1+r/n)^(nt)` and `FV = PV e^(rt)`. Cell 3: 1050.00, 1050.62, 1050.95, 1051.16, 1051.27, 1051.27 and 5.0000, 5.0625, 5.0945, 5.1162, 5.1267, 5.1271%. Cell 6 EAR formulas. Cell 7: ln(1.05) = 0.048790 and the round trip to 5.0000%. Cell 8: the limit.
- TVM2: 1105.17, 1404.95, weighted rate 6.8000%; three-rate case 1323.13 and 6.2222%; the derivation in cell 6 (valid as stated for consecutive periods; see P15).
- TVM3 cell 3 formulas (the two interpolation forms are identical). Cell 4: 6.08% (0.060848) and 0.903327 (= sqrt(0.96 x 0.85)) (merge). Cell 6 logic for both interpolation and extrapolation branches. Cell 8 arithmetic 5.03% is right for the inputs given (the inputs are the problem, E19) (merge).
- TVM4: `AtMat = 1/DF`; 0.904837, 1.105171; rate recovery 0.0500; interpolated 0.886920 and 1.127497; interpolating DF and interpolating AtMat give reciprocal results (true in general, since log-linear in one is log-linear in the other).
- NB0: bill prices 99.5025 (2%, 0.25 years), 98.5222 (3%, 0.5 years), 98.7654 (2.5%, 0.5 years); bond prices 101.9129 (2 years, 5% quarterly at 4%) and 100.9779 (1 year, 4% semi-annual at 3%); total 401.16; all listed cash flows; aggregated flow list.
- Cash-flow sign convention: buyer's view (price negative at t = 0, receipts positive), consistent across `Bank_bill`, `Bond`, `Portfolio`.
- `Bank_bill.set_ytm` / `set_price` are exact inverses (99 gives 4.0404%).
- `Bond.set_ytm` annuity formula equals the explicit sum of discounted flows for every case tried, including negative yields (merge, one case); the final flow is face plus last coupon; a par bond prices at 100 (NB1 cell 16).
- `ZeroCurve`: `add_zero_rate` and `add_discount_factor` are mutually consistent; NB1 cell 6 discount factors 0.993769, 0.985112, 0.951229, 0.900325, 0.835270; interpolated 2.5-year zero 3.1000%, 1.5-year zero 2.1667%, AtMat 1.033034, DF 0.968022; `get_zero_rate` via AtMat is consistent with `get_discount_factor`. Interpolation **between** sorted nodes is correct.
- NB1 cell 12 NPV 2373.2525. Cell 14 bill price 98.5222; cell 18 bond price 1076.5168 and bill price 96.6184 (merge).
- NB2 cell 0: the bootstrap formula `DF(T) = (Price - PV of earlier flows)/final flow` is correct; the example (98.75 gives 0.9875) is correct. Cell 4: all prices (98.7654, 97.0874, 99.0502, 98.2409) and discount factors (0.987654, 0.970874, 0.933374, 0.840499) reproduced by hand. Each of the four input instruments reprices to exactly 0.0 on the bootstrapped curve. Implied continuous zero rates 4.969%, 5.912%, 6.895%, 8.688% (merge).
- The discount factor from a bill (`price/face`) is independent of the yield convention, so mixing a simple-yield bill with a compounded-yield bond in the bootstrap is internally sound.
- Edge cases that behave correctly: zero and negative bill yields; negative bond yields; bootstrap with negative rates (discount factors above 1, negative zero rates, as expected); interpolation between t = 0 and the first node on a bootstrapped curve returns the first node's zero rate (flat), which is the right behaviour for the method.
- No claim is made anywhere in the repository about accrued interest, ex-interest or the Australian Government bond formula, so there is nothing incorrect on those topics (they are absent: G12).

From the content review:

- With all dependencies installed, all eight notebooks execute top to bottom with no errors, and every text output matches the stored output.
- The four `time_value_of_money/` links, the two `.py` links and the `LICENSE` link in the README resolve.
- `pip install -e .` works.

---

## Decisions needed

1. **What is this week for: OOP, yield curves, or both?** The README frames it as an OOP repository; the name, NB1, NB2 and the TVM folder are fixed income. Options: (a) both, stated plainly, with OOP as the method and a working bootstrapped curve as the product; (b) OOP first, finance light; (c) yield curves first, with classes supplied instead of taught. **Recommendation: (a).** It needs NB0 split into two sittings (P4) and a real finance payoff at the end (G8, G10, G17, G19). This choice sets the README, the objectives and the time budget.
2. **Order and shape of the content.** Options: (a) keep eight notebooks and renumber into one sequence (TVM first); (b) merge the four TVM notebooks into two (S4), split NB0 into two (P4), keep NB1 and NB2, and turn OV into a README section or reference page: seven notebooks in one sequence. **Recommendation: (b).**
3. **Exercises: here or in `FM_labs`?** The labs and tutorial were moved to `FM_labs`, which was not reviewed. Options: (a) add "Your turn" exercises with collapsed solutions inside each notebook, as in FM_intro, and keep `FM_labs` for assessed work; (b) rely on `FM_labs` only and link to it. **Recommendation: (a)**, and attach `FM_labs` so that overlap can be checked and so that the renames in Decision 5 can be applied there in the same pass.
4. **Graphviz in OV.** Options: (a) delete the code cell and embed a committed image; (b) redraw with matplotlib; (c) keep graphviz and add a devcontainer that installs the binary. **Recommendation: (a)**, with the diagram corrected (E21). It removes a system dependency for a static picture.
5. **Renames and API changes** (`Bank_bill` to `BankBill`, `AtMat` to `accumulation_factor` or similar, `YieldCurve` to `BootstrappedCurve`, module names, getters and setters to attributes or properties, pricing in `__init__`). These improve the code as a model but break `FM_labs` and any student code from earlier cohorts. Options: (a) rename everything now and update `FM_labs` in the same pass; (b) rename the PEP 8 violations only (`Bank_bill`, `AtMats`/`get_AtMat`) and keep the rest; (c) keep all names and add a note. **Recommendation: (a) if `FM_labs` can be updated together, otherwise (b).** The behavioural fixes (E2, E3, E12, E13, E14, E17, E18, E23) should be made in every case.
6. **How should a portfolio hold cash flows?** Netted by date (one amount per maturity) or as a plain list of all flows? Either works once `npv` is fixed (E3). **Recommendation: keep the list** (simplest), fix `npv` to iterate over pairs, and show netting as an exercise.
7. Not applicable to this version.
8. Not applicable to this version.
9. **Data.** Should the week use real Australian yields (a committed CSV with a date, for example ACGB and BBSW levels) or stay with illustrative round numbers? **Recommendation:** a small committed CSV of real or realistic yields, labelled, used in NB2 and one exercise; round numbers for the first worked example.
10. **Tests.** Add a small `tests/` folder and a short section on testing a class (keeps `pytest` in requirements and would have caught E2 to E4), or drop pytest? **Recommendation: add them.** It is a natural fit for a week about building reusable code, and "NPV of a portfolio equals the sum of its parts" and "a bootstrapped curve reprices its inputs to zero" are ready-made tests.
11. **Week position.** Week order is not confirmed. This repository assumes only FM_intro for Python but needs more than FM_intro gives (classes, `zip`, `enumerate`). If it is week 2, NB0 must be gentler (G1, G2, P4); if it follows a week that uses more pandas and plotting, less so. Please confirm where it sits.
12. **What should the curve do outside its nodes?** This sets the corrected numbers in NB1 (E2, E14, E23). Below the first node, options: (a) `ZeroCurve` always holds DF(0) = 1 and interpolates log-linearly to the first node, which is a flat zero rate over that stretch (NB1 portfolio NPV 38.51); (b) raise an error for any maturity below the first node and make the student add the time-0 point; (c) extrapolate the zero rate linearly (38.54). Beyond the last node, options: (i) raise a clear `ValueError`; (ii) extend the last segment's forward rate flat. **Recommendation: (a) below the first node, and (i) beyond the last node**, both documented in the class docstring and in NB1. (a) matches what the bootstrap already does; (i) keeps students from valuing cash flows the curve knows nothing about.
13. **How general should the bootstrap be?** As written it handles bills, a 1-year semi-annual bond, and annual-coupon bonds at consecutive whole years (E12, E13). Options: (a) minimum fix: sort, reset, reject duplicates, allow non-integer maturities, and raise a clear error naming the uncovered coupon date; (b) as (a), plus a root-finding bootstrap that handles more than one cash flow beyond the last node, so that a semi-annual curve past one year can be built; (c) as (a), with (b) set as an extension exercise or lab. **Recommendation: (c).** (a) is needed in any case; the general method is a good stretch task but would crowd the core notebook.
14. **How much market convention is in scope?** Day count (actual/365 for bills), accrued interest, clean and dirty prices, the Australian Government bond formula, duration and DV01 are all absent (G12), and bills and bonds are bootstrapped into one curve without comment (P18). Options: (a) keep time as a float in years and add one explicit "simplifications" box naming each omission and where it is covered; (b) as (a), plus bills take days and price on actual/365; (c) full market conventions for bills and bonds. **Recommendation: (b).** The bill change is small and gives a real-market formula early; full bond conventions belong later or in a lab. If the hedging lab in `FM_labs` uses DV01, it needs to be defined somewhere before that lab. The convention statements not yet confirmed against a source (7-day ex-interest period, 3-decimal rounding, which instruments go in which curve) must be checked against the AOFM page before they are written into teaching text.

## Suggested priority

1. **Unblock students**: E1, E10, E8, E9, E6, E7, P1.
2. **Fix the wrong numbers and the code behind them**: E2, E3, E4, E5, E20, E23, E12, E13, E14, E17, E18, E19 (after Decisions 6, 12 and 13).
3. **Correct the finance statements**: E16, E22, G18, P15, P20, P21, P22.
4. **Make it teachable after FM_intro**: G1, G2, G3, G4, P4, P5, S1, S2, S3, S5, S6.
5. **Add practice and structure**: P2, P3, S7, S8.
6. **Give the week its finance payoff**: G6, G8, G9, G10, G11, G12, G17, G19, G20, P12.
7. **Code as a model and polish**: P10, P17, P18, X1 to X22 (subject to Decision 5).

---

## Appendix: mapping of original finding IDs

Every finding in the two source reviews appears in this report. "CR" is the content review (90 findings: E1 to E22, G1 to G17, S1 to S9, P1 to P20, X1 to X22). "FR" is the finance review (30 findings: F1 to F30, of which F1 to F10 were rated Wrong, F11 to F17 Misleading, F18 to F24 Imprecise, F25 to F30 Missing).

### Content review

| Original | Here | Original | Here | Original | Here | Original | Here |
|---|---|---|---|---|---|---|---|
| CR E1 | E1 | CR E2 | E2 | CR E3 | E3 | CR E4 | E4 |
| CR E5 | E5 | CR E6 | E6 | CR E7 | E7 | CR E8 | E8 |
| CR E9 | E9 | CR E10 | E10 | CR E11 | E11 | CR E12 | E12 |
| CR E13 | E13 | CR E14 | E14 | CR E15 | E15 | CR E16 | E16 |
| CR E17 | E17 | CR E18 | E18 | CR E19 | E19 | CR E20 | E20 |
| CR E21 | E21 | CR E22 | E22 | CR G1 | G1 | CR G2 | G2 |
| CR G3 | G3 | CR G4 | G4 | CR G5 | G5 | CR G6 | G6 |
| CR G7 | G7 | CR G8 | G8 | CR G9 | G9 | CR G10 | G10 |
| CR G11 | G11 | CR G12 | G12 | CR G13 | G13 | CR G14 | G14 |
| CR G15 | G15 | CR G16 | G16 | CR G17 | G17 | CR S1 | S1 |
| CR S2 | S2 | CR S3 | S3 | CR S4 | S4 | CR S5 | S5 |
| CR S6 | S6 | CR S7 | S7 | CR S8 | S8 | CR S9 | S9 |
| CR P1 | P1 | CR P2 | P2 | CR P3 | P3 | CR P4 | P4 |
| CR P5 | P5 | CR P6 | P6 | CR P7 | P7 | CR P8 | P8 |
| CR P9 | P9 | CR P10 | P10 | CR P11 | P11 | CR P12 | P12 |
| CR P13 | P13 | CR P14 | P14 | CR P15 | P15 | CR P16 | P16 |
| CR P17 | **G20** | CR P18 | **P17** | CR P19 | **P18** | CR P20 | **P19** |
| CR X1 | X1 | CR X2 | X2 | CR X3 | X3 | CR X4 | X4 |
| CR X5 | X5 | CR X6 | X6 | CR X7 | X7 | CR X8 | X8 |
| CR X9 | X9 | CR X10 | X10 | CR X11 | X11 | CR X12 | X12 |
| CR X13 | X13 | CR X14 | X14 | CR X15 | X15 | CR X16 | X16 |
| CR X17 | X17 | CR X18 | X18 | CR X19 | X19 | CR X20 | X20 |
| CR X21 | X21 | CR X22 | X22 (duration item also in P22) | | | | |

Only four content-review IDs changed: P17 moved to G20 (it is a gap, merged with FR F29), and P18, P19, P20 moved up one place to P17, P18, P19.

### Finance review

| Original | Rating | Here | Note |
|---|---|---|---|
| FR F1 | Wrong | E2 | Merged with CR E2 |
| FR F2 | Wrong | E3 | Merged with CR E3 |
| FR F3 | Wrong | E4 | Merged with CR E4 |
| FR F4 | Wrong | E19 | Merged with CR E19 |
| FR F5 | Wrong | E22 | Merged with CR E22 |
| FR F6 | Wrong | E13, E14 | Bootstrap order and duplicates in E13; unsorted `ZeroCurve` nodes in E14 |
| FR F7 | Wrong | E12, E13 | Non-integer maturity in E12; gaps in E13; general method in Decision 13 |
| FR F8 | Wrong | E14 | Merged with CR E14; single-node behaviour corrected at the merge |
| FR F9 | Wrong | E18 | Merged with CR E18 |
| FR F10 | Wrong | E16 | Merged with CR E16 |
| FR F11 | Misleading | E17 | Merged with CR E17; includes the false NB1 cell 4 claim |
| FR F12 | Misleading | E20 | Merged with CR E20 |
| FR F13 | Misleading | P15 | Merged with CR P15; forward-rate part also in G8 |
| FR F14 | Misleading | G18 | New row |
| FR F15 | Misleading | G12 | Merged with CR G12; conventions confirmed against the ASX guide |
| FR F16 | Misleading | E23 | New row |
| FR F17 | Misleading | P18 | Merged with CR P19 |
| FR F18 | Imprecise | E22 | Part (b) of E22 |
| FR F19 | Imprecise | E22 | Part (c) of E22 |
| FR F20 | Imprecise | P20 | New row; OV cell 8 item also in X20 |
| FR F21 | Imprecise | G12 | Bond part of G12; `frequency=4` default in P13 |
| FR F22 | Imprecise | P21 | New row |
| FR F23 | Imprecise | X3, P16, G18 | "AtMat" in X3; "Annual yield" in P16; NB1 cell 0 compounding basis in G18 |
| FR F24 | Imprecise | P22 | New row; duration item also noted in X22 |
| FR F25 | Missing | G6 | Merged with CR G6 |
| FR F26 | Missing | G8 | Merged with CR G8 |
| FR F27 | Missing | G19 | New row |
| FR F28 | Missing | G17 | Merged with CR G17; zero-rate printing also in G10 |
| FR F29 | Missing | G20 | Merged with CR P17 |
| FR F30 | Missing | G12 | Merged with CR G12 |

### Count check

| | Count |
|---|---|
| Content review IDs mapped | 22 E + 17 G + 9 S + 20 P + 22 X = 90 of 90 |
| Finance review IDs mapped | 30 of 30 |
| Rows here | 23 E + 20 G + 9 S + 22 P + 22 X = 96 |
| Rows here that come from the content review | 90 (each content-review finding keeps its own row) |
| New rows that come only from the finance review | 6: E23 (F16), G18 (F14), G19 (F27), P20 (F20), P21 (F22), P22 (F24) |
| Finance findings folded into content-review rows | 24 (F1 to F13, F15, F17 to F19, F21, F23, F25, F26, F28 to F30) |
| 90 + 6 | 96 |

The remaining two sections of the finance review ("Verified correct" and "Not verified") are carried into "Verified correct" and "How this was checked" above.
