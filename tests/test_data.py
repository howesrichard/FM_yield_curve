"""Tests for the committed data files in data/. Run with: python3 -m pytest"""

import csv
import hashlib
import os

import pytest

from curve_classes_and_functions import YieldCurve
from instrument_classes import BankBill, Bond, Portfolio

DATA_FOLDER = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data")

# FM_options (week 6) holds a byte-for-byte copy of the zero curve file. If
# this value ever changes, both repositories must change together.
ZERO_CURVE_SHA256 = "5d838994ce043eefdcf17b1209602e26b96ff0957e8126208a030e31e33592d0"


def read_rows(file_name):
    """Return the rows of a CSV file in data/ as a list of dictionaries."""
    with open(os.path.join(DATA_FOLDER, file_name), newline="") as file:
        return list(csv.DictReader(file))


def build_input_portfolio():
    """Turn data/bootstrap_inputs_2026-12-16.csv into a Portfolio, as notebook 6 does."""
    portfolio = Portfolio()
    for row in read_rows("bootstrap_inputs_2026-12-16.csv"):
        maturity = float(row["maturity_years"])
        ytm = float(row["yield_percent"]) / 100
        if row["instrument"] == "bank_bill":
            instrument = BankBill(face_value=100, maturity=maturity, ytm=ytm)
        else:
            coupon = float(row["coupon_percent"]) / 100
            frequency = int(row["frequency"])
            instrument = Bond(100, maturity, coupon, frequency, ytm=ytm)
        portfolio.add_instrument(instrument)
    return portfolio


def test_bootstrap_inputs_reproduce_the_committed_zero_curve():
    portfolio = build_input_portfolio()
    assert len(portfolio.get_bank_bills()) == 2
    assert len(portfolio.get_bonds()) == 9
    curve = YieldCurve()
    curve.set_constituent_portfolio(portfolio)
    curve.bootstrap()

    committed = read_rows("zero_curve_2026-12-16.csv")
    nodes = curve.get_nodes()
    assert len(nodes) == len(committed) == 11
    for (maturity, zero_rate, discount_factor), row in zip(nodes, committed):
        assert maturity == float(row["maturity_years"])
        assert zero_rate == pytest.approx(float(row["zero_rate"]), abs=1e-7)
        assert discount_factor == pytest.approx(float(row["discount_factor"]), abs=1e-7)
        # The values print exactly as the committed file has them
        assert f"{zero_rate:.8f}" == row["zero_rate"]
        assert f"{discount_factor:.8f}" == row["discount_factor"]

    for instrument in portfolio.get_instruments():
        assert abs(curve.npv(instrument)) < 1e-9
    assert abs(curve.npv(portfolio)) < 1e-9


def test_par_bonds_in_the_inputs_are_priced_at_face_value():
    for bond in build_input_portfolio().get_bonds():
        assert bond.price == pytest.approx(100)
        assert bond.coupon == bond.ytm


def test_zero_curve_file_is_the_one_week_6_copied():
    with open(os.path.join(DATA_FOLDER, "zero_curve_2026-12-16.csv"), "rb") as file:
        digest = hashlib.sha256(file.read()).hexdigest()
    assert digest == ZERO_CURVE_SHA256


def test_rba_yields_file_has_the_seven_published_series():
    rows = read_rows("rba_yields_2026-12-16.csv")
    assert len(rows) == 7
    assert [row["series_id"] for row in rows] == [
        "FIRMMBAB30D", "FIRMMBAB90D", "FIRMMBAB180D",
        "FCMYGBAG2D", "FCMYGBAG3D", "FCMYGBAG5D", "FCMYGBAG10D",
    ]
    assert [float(row["yield_percent"]) for row in rows] == [
        4.81, 4.94, 5.22, 4.465, 4.326, 4.340, 4.668,
    ]
    assert set(row["date"] for row in rows) == {"16-Dec-2026"}


def test_published_inputs_match_the_rba_yields_file():
    published = {}
    for row in read_rows("rba_yields_2026-12-16.csv"):
        published[row["series_id"]] = float(row["yield_percent"])
    interpolated = 0
    for row in read_rows("bootstrap_inputs_2026-12-16.csv"):
        if row["source"] == "interpolated":
            interpolated += 1
        else:
            series_id = row["source"].split()[-1]
            assert float(row["yield_percent"]) == published[series_id]
    assert interpolated == 6
