"""Build the committed data files in data/ from the RBA statistical tables.

For maintainers only: students do not need to run this. The notebooks read
the committed files. Running it on a later date does NOT change the snapshot
date (it is fixed below), but changing SNAPSHOT_DATE changes every number the
notebooks quote, and the zero curve file is copied byte for byte by
FM_options (week 6), so both repositories must then change together.

Run from the repository root:

    python3 tools/build_data.py                    download the two RBA tables
    python3 tools/build_data.py --offline FOLDER   read saved copies in FOLDER
                                                   (f1-data.csv and f2-data.csv)
    python3 tools/build_data.py --output FOLDER    write somewhere other than data/

Writes three files:

    rba_yields_2026-12-16.csv        the seven published yields on the snapshot date
    bootstrap_inputs_2026-12-16.csv  two bills and nine par bonds on a half-year grid
    zero_curve_2026-12-16.csv        the zero curve bootstrapped from those inputs

Sources (Reserve Bank of Australia, Statistical Tables):

    F1 Interest Rates and Yields - Money Market - Daily
        https://www.rba.gov.au/statistics/tables/csv/f1-data.csv
    F2 Capital Market Yields - Government Bonds - Daily
        https://www.rba.gov.au/statistics/tables/csv/f2-data.csv
"""

import argparse
import csv
import io
import os
import sys
import urllib.request

REPOSITORY_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, REPOSITORY_ROOT)

from curve_classes_and_functions import YieldCurve  # noqa: E402
from instrument_classes import BankBill, Bond, Portfolio  # noqa: E402

SNAPSHOT_DATE = "16-Dec-2026"
FILE_DATE = "2026-12-16"
F1_URL = "https://www.rba.gov.au/statistics/tables/csv/f1-data.csv"
F2_URL = "https://www.rba.gov.au/statistics/tables/csv/f2-data.csv"

# (series identifier, instrument, tenor label, maturity in years, nominal days)
F1_SERIES = [
    ("FIRMMBAB30D", "bank_bill", "1 month", 30 / 365, 30),
    ("FIRMMBAB90D", "bank_bill", "3 months", 90 / 365, 90),
    ("FIRMMBAB180D", "bank_bill", "6 months", 180 / 365, 180),
]
F2_SERIES = [
    ("FCMYGBAG2D", "government_bond", "2 years", 2.0, ""),
    ("FCMYGBAG3D", "government_bond", "3 years", 3.0, ""),
    ("FCMYGBAG5D", "government_bond", "5 years", 5.0, ""),
    ("FCMYGBAG10D", "government_bond", "10 years", 10.0, ""),
]
# Grid points of the bootstrap that the RBA publishes, and where each comes from
PUBLISHED_SOURCES = {
    2.0: "RBA F2 FCMYGBAG2D",
    3.0: "RBA F2 FCMYGBAG3D",
    5.0: "RBA F2 FCMYGBAG5D",
}


def read_table(url, offline_path=None):
    """Return {series identifier: value on the snapshot date} for one RBA table.

    Columns are found by the "Series ID" row, never by position.
    """
    if offline_path:
        with open(offline_path, encoding="utf-8-sig") as file:
            text = file.read()
    else:
        request = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(request, timeout=60) as response:
            text = response.read().decode("utf-8-sig")
    rows = list(csv.reader(io.StringIO(text)))
    series_ids = None
    snapshot_row = None
    for row in rows:
        if row and row[0] == "Series ID":
            series_ids = row
        if row and row[0] == SNAPSHOT_DATE:
            snapshot_row = row
    if series_ids is None or snapshot_row is None:
        raise ValueError(f"could not find the Series ID row or the {SNAPSHOT_DATE} row in {url}")
    values = {}
    for position, series_id in enumerate(series_ids):
        if position < len(snapshot_row):
            values[series_id] = snapshot_row[position]
    return values


def write_rba_yields(path, f1_values, f2_values):
    """Write the seven published yields, exactly as the RBA prints them."""
    rows = []
    for series_id, instrument, tenor, years, days in F1_SERIES:
        rows.append([SNAPSHOT_DATE, instrument, tenor, f"{years:.6f}", days, f1_values[series_id],
                     "simple interest, actual/365", "F1", series_id])
    for series_id, instrument, tenor, years, days in F2_SERIES:
        rows.append([SNAPSHOT_DATE, instrument, tenor, f"{years:.6f}", days, f2_values[series_id],
                     "compounded twice a year", "F2", series_id])
    with open(path, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["date", "instrument", "tenor", "maturity_years", "days", "yield_percent",
                         "yield_basis", "rba_table", "series_id"])
        writer.writerows(rows)


def interpolate_linearly(known_yields, maturity):
    """Return the yield at a maturity, on a straight line between the two published neighbours."""
    published = sorted(known_yields)
    for left, right in zip(published[:-1], published[1:]):
        if left <= maturity <= right:
            slope = (known_yields[right] - known_yields[left]) / (right - left)
            return known_yields[left] + slope * (maturity - left)
    raise ValueError(f"maturity {maturity} is outside the published yields")


def write_bootstrap_inputs(path, f1_values, f2_values):
    """Write two bills and nine par bonds on a half-year grid.

    The simple bootstrap needs every coupon date to be a curve node. Bills
    use maturities of exactly 0.25 and 0.5 years. Bond yields at grid points
    the RBA does not publish are linearly interpolated in maturity between
    the 0.5-year bill and the 2, 3 and 5-year bonds, rounded to three decimals.
    """
    known_yields = {
        0.5: float(f1_values["FIRMMBAB180D"]),
        2.0: float(f2_values["FCMYGBAG2D"]),
        3.0: float(f2_values["FCMYGBAG3D"]),
        5.0: float(f2_values["FCMYGBAG5D"]),
    }
    rows = [
        ["bank_bill", "0.25", f"{float(f1_values['FIRMMBAB90D']):.2f}", "", "",
         "RBA F1 FIRMMBAB90D"],
        ["bank_bill", "0.50", f"{float(f1_values['FIRMMBAB180D']):.2f}", "", "",
         "RBA F1 FIRMMBAB180D"],
    ]
    for half_years in range(2, 11):
        maturity = half_years / 2
        source = PUBLISHED_SOURCES.get(maturity, "interpolated")
        # The tiny addition stops a value such as 4.3965 rounding down by float error
        yield_text = f"{interpolate_linearly(known_yields, maturity) + 1e-9:.3f}"
        rows.append(["par_bond", f"{maturity:.2f}", yield_text, yield_text, 2, source])
    with open(path, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["instrument", "maturity_years", "yield_percent", "coupon_percent",
                         "frequency", "source"])
        writer.writerows(rows)


def write_zero_curve(inputs_path, path):
    """Bootstrap the inputs file with YieldCurve and write the zero curve (8 decimals)."""
    portfolio = Portfolio()
    with open(inputs_path, newline="") as file:
        for row in csv.DictReader(file):
            maturity = float(row["maturity_years"])
            ytm = float(row["yield_percent"]) / 100
            if row["instrument"] == "bank_bill":
                portfolio.add_instrument(BankBill(face_value=100, maturity=maturity, ytm=ytm))
            else:
                coupon = float(row["coupon_percent"]) / 100
                frequency = int(row["frequency"])
                portfolio.add_instrument(Bond(100, maturity, coupon, frequency, ytm=ytm))
    curve = YieldCurve()
    curve.set_constituent_portfolio(portfolio)
    curve.bootstrap()
    with open(path, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["maturity_years", "zero_rate", "discount_factor"])
        for maturity, zero_rate, discount_factor in curve.get_nodes():
            writer.writerow([f"{maturity:.2f}", f"{zero_rate:.8f}", f"{discount_factor:.8f}"])


def main():
    parser = argparse.ArgumentParser(description="Build the data files for FM_yield_curve.")
    parser.add_argument("--offline", metavar="FOLDER",
                        help="read f1-data.csv and f2-data.csv from FOLDER instead of downloading")
    parser.add_argument("--output", metavar="FOLDER", default=os.path.join(REPOSITORY_ROOT, "data"),
                        help="folder to write the three files to (default: data/)")
    arguments = parser.parse_args()

    f1_path = None
    f2_path = None
    if arguments.offline:
        f1_path = os.path.join(arguments.offline, "f1-data.csv")
        f2_path = os.path.join(arguments.offline, "f2-data.csv")
    f1_values = read_table(F1_URL, f1_path)
    f2_values = read_table(F2_URL, f2_path)

    os.makedirs(arguments.output, exist_ok=True)
    yields_path = os.path.join(arguments.output, f"rba_yields_{FILE_DATE}.csv")
    inputs_path = os.path.join(arguments.output, f"bootstrap_inputs_{FILE_DATE}.csv")
    curve_path = os.path.join(arguments.output, f"zero_curve_{FILE_DATE}.csv")
    write_rba_yields(yields_path, f1_values, f2_values)
    write_bootstrap_inputs(inputs_path, f1_values, f2_values)
    write_zero_curve(inputs_path, curve_path)
    for path in (yields_path, inputs_path, curve_path):
        print("wrote", path)


if __name__ == "__main__":
    main()
