import pandas as pd
import pytest

from analytics.periods import filter_period


@pytest.fixture
def series():
    dates = pd.to_datetime(
        [
            "2025-03-30",
            "2025-03-31",
            "2025-09-30",
            "2025-12-31",
            "2026-02-28",
            "2026-03-31",
        ]
    )

    prices = pd.DataFrame(
        {
            "date": dates,
            "close": [100, 105, 110, 115, 120, 125],
        }
    )

    return {
        "CAC 40": prices.copy(),
        "STMicroelectronics": prices.copy(),
        "Capgemini": prices.copy(),
    }


@pytest.mark.parametrize(
    ("period", "expected_length", "first_date"),
    [
        ("1M", 2, "2026-02-28"),
        ("3M", 3, "2025-12-31"),
        ("6M", 4, "2025-09-30"),
        ("1Y", 5, "2025-03-31"),
    ],
)
def test_filter_period(series, period, expected_length, first_date):
    result = filter_period(series, period)

    assert result.keys() == series.keys()

    for prices in result.values():
        assert len(prices) == expected_length
        assert prices["date"].iloc[0] == pd.Timestamp(first_date)
        assert prices["date"].iloc[-1] == pd.Timestamp("2026-03-31")


def test_invalid_period(series):
    with pytest.raises(ValueError, match="Période invalide"):
        filter_period(series, "2Y")


def test_empty_series():
    with pytest.raises(ValueError, match="Aucune donnée"):
        filter_period({}, "1M")


def test_insufficient_data(series):
    short_series = {name: prices.tail(1) for name, prices in series.items()}

    with pytest.raises(ValueError, match="Données insuffisantes"):
        filter_period(short_series, "1M")


def test_original_data_unchanged(series):
    original = series["CAC 40"].copy()

    filter_period(series, "1M")

    pd.testing.assert_frame_equal(series["CAC 40"], original)
