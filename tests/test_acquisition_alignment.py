"""Vérifie que les données acquises passent dans l'alignement, sur des cours fictifs."""

from pathlib import Path

import pandas as pd

from analytics.alignment import align_series
from data.prices import normalize_prices

FIXTURES = Path(__file__).parent / "fixtures"


def load_fixture(name):
    raw = pd.read_csv(FIXTURES / f"{name}.csv", index_col="Date", parse_dates=True)
    return normalize_prices(raw, name)


def test_fixtures_align_on_common_dates():
    names = ["cac40", "stmicroelectronics", "capgemini"]

    aligned, removed = align_series({name: load_fixture(name) for name in names})

    expected = [pd.Timestamp(day) for day in ("2026-01-05", "2026-01-06", "2026-01-09")]
    for prices in aligned.values():
        assert prices["date"].tolist() == expected
    assert removed == {"cac40": 2, "stmicroelectronics": 2, "capgemini": 1}
