# Data files for FM_yield_curve

Three small files. Every notebook this week runs from them, with no network connection.

### rba_yields_2026-12-16.csv

```text
What it is:        Seven yields published for 16 December 2026: three bank bill rates and
                   four Australian Government bond yields.
Source:            Reserve Bank of Australia, Statistical Tables.
                   F1 "Interest Rates and Yields - Money Market - Daily"
                   (https://www.rba.gov.au/statistics/tables/csv/f1-data.csv),
                   series FIRMMBAB30D, FIRMMBAB90D, FIRMMBAB180D.
                   F2 "Capital Market Yields - Government Bonds - Daily"
                   (https://www.rba.gov.au/statistics/tables/csv/f2-data.csv),
                   series FCMYGBAG2D, FCMYGBAG3D, FCMYGBAG5D, FCMYGBAG10D.
                   Inside table F1 the "Source" row gives ASX for the three bank bill
                   series; inside table F2 it gives RBA for the four bond series.
Retrieved:         23 December 2026. Snapshot date: 16 December 2026, the latest date
                   present in both tables when they were retrieved.
How it was made:   python3 tools/build_data.py (downloads the two tables), or
                   python3 tools/build_data.py --offline <folder> (reads saved copies).
Shape:             7 rows by 9 columns; one date.
Columns and units: date (dd-Mon-yyyy); instrument (bank_bill or government_bond);
                   tenor (the RBA's label); maturity_years (years; days / 365 for the
                   bills); days (nominal days to maturity, bills only);
                   yield_percent (per cent a year, as published); yield_basis (how the
                   yield turns into interest); rba_table (F1 or F2); series_id (the
                   RBA's series identifier).
Price basis:       not a price file.
Missing values:    days is empty for the four bonds. Left empty in the file, never filled.
Caveats:           The RBA's titles for the bill series are "EOD 1-month BABs/NCDs",
                   "EOD 3-month BABs/NCDs" and "EOD 6-month BABs/NCDs" (bank accepted
                   bills and negotiable certificates of deposit); 30, 90 and 180 days
                   are nominal maturities taken from the series identifiers. Bank paper
                   and government bonds are different borrowers, so the step between
                   the 6-month and 2-year yields is not purely an effect of maturity.
                   The RBA describes the bond yields as interpolated.
                   Redistribution and attribution terms for RBA data are for the course
                   owner to confirm (see "Terms of use" below).
```

### bootstrap_inputs_2026-12-16.csv

```text
What it is:        The eleven instruments notebook 6 bootstraps: two bank bills and nine
                   par bonds, one every half year out to 5 years.
Source:            Derived from rba_yields_2026-12-16.csv.
Retrieved:         23 December 2026. Snapshot date: 16 December 2026.
How it was made:   python3 tools/build_data.py (the same script, same run).
Shape:             11 rows by 6 columns.
Columns and units: instrument (bank_bill or par_bond); maturity_years (years);
                   yield_percent (per cent a year; simple interest for the bills,
                   compounded twice a year for the bonds); coupon_percent (per cent a
                   year, equal to the yield, so each bond is priced at par);
                   frequency (coupons a year); source (the RBA series, or "interpolated").
Price basis:       not a price file.
Missing values:    coupon_percent and frequency are empty for the two bills. Left empty
                   in the file, never filled.
Caveats:           Five numbers are published (the 3-month and 6-month bill rates and
                   the 2, 3 and 5-year bond yields). The other six, labelled
                   "interpolated", are OUR straight-line interpolation in maturity
                   between the published 6-month, 2, 3 and 5-year yields, rounded to
                   three decimals; the RBA does not publish them. Bill maturities of
                   0.25 and 0.5 years stand for nominal 90 and 180-day bills, so that
                   every coupon date is a node of the curve. The 2, 3 and 5-year yields
                   are treated as par bonds with exactly those maturities.
                   Redistribution and attribution terms for RBA data are for the course
                   owner to confirm (see "Terms of use" below).
```

### zero_curve_2026-12-16.csv

```text
What it is:        The zero curve bootstrapped from bootstrap_inputs_2026-12-16.csv:
                   eleven nodes from 0.25 to 5 years. Notebook 7 loads it.
Source:            Derived from bootstrap_inputs_2026-12-16.csv.
Retrieved:         23 December 2026. Snapshot date: 16 December 2026.
How it was made:   python3 tools/build_data.py, which bootstraps the inputs with
                   YieldCurve. The same loop is in notebook 6 section 8 and in
                   tests/test_data.py, which checks that it still reproduces this file.
Shape:             11 rows by 3 columns.
Columns and units: maturity_years (years); zero_rate (a decimal, continuously
                   compounded, 8 decimal places); discount_factor (a number, 8 decimal
                   places).
Price basis:       not a price file.
Missing values:    none.
Caveats:           A teaching curve with the simplifications listed in notebook 6
                   section 11 (it mixes bank bills and government bonds, among others).
                   FM_options (week 6) holds a byte-for-byte copy of this file, SHA-256
                   5d838994ce043eefdcf17b1209602e26b96ff0957e8126208a030e31e33592d0.
                   If this file is ever rebuilt, both weeks change together.
                   Redistribution and attribution terms for RBA data are for the course
                   owner to confirm (see "Terms of use" below).
```

## Terms of use

Source: Reserve Bank of Australia 2026 (Statistical Tables F1 and F2).

For the course owner to confirm before this repository is shared more widely. The RBA's
"Copyright and Disclaimer Notice" (<https://www.rba.gov.au/copyright/>, read on 23 December
2026) says that:

- most RBA material may be reproduced under a Creative Commons Attribution 4.0 licence if the
  RBA is attributed in the form "Source: Reserve Bank of Australia [year]" or "Source: RBA [year]";
- financial data published by the RBA has its own terms (section 5 of the notice), which include
  not implying that the RBA endorses any use of the data;
- material shown as having a third-party source may not be reproduced without that third
  party's consent.

The last point matters here: table F1 gives **ASX** as the source of the three bank bill
series. Whether ASX's terms allow those three numbers to be committed to a course repository
has not been checked.

## Using these files

The notebooks run from these files. The live download in notebook 6 is optional
(`USE_LIVE_DATA = True`) and gives a later date and different numbers. Rerunning
`tools/build_data.py` with a different snapshot date changes the numbers quoted in the
notebooks, so the course refreshes all its snapshots together once a year and recomputes the
number tables.
