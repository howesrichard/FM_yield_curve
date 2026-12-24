"""The finished tests for macaulay_duration (AI session 2, sections 2 and 6).

The notebook copies this file to output/test_duration.py. It is not run from here.
"""

import pytest

from instrument_classes import Bond
from duration_tools import macaulay_duration


def test_five_year_par_bond():
    bond = Bond(face_value=100, maturity=5, coupon=0.0434, frequency=2, ytm=0.0434)
    assert macaulay_duration(bond) == pytest.approx(4.5482, abs=0.0001)


def test_modified_duration_matches_the_yield_bump():
    bond = Bond(face_value=100, maturity=5, coupon=0.0434, frequency=2, ytm=0.0434)
    modified_duration = macaulay_duration(bond) / (1 + bond.ytm / bond.frequency)
    assert modified_duration == pytest.approx(4.4516, abs=0.0001)


def test_single_payment_returns_its_maturity():
    bond = Bond(face_value=100, maturity=3, coupon=0, frequency=2, ytm=0.05)
    assert macaulay_duration(bond) == pytest.approx(3)
