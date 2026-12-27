import pandas as pd
import pytest

from data.prices import normalize_prices


def make_raw(dates, closes):
    index = pd.DatetimeIndex(dates, tz="Europe/Paris", name="Date")
    return pd.DataFrame({"Open": closes, "Close": closes}, index=index)


def test_returns_sorted_dates_without_timezone():
    raw = make_raw(["2026-01-06", "2026-01-05"], [11.0, 10.0])

    prices = normalize_prices(raw, "TEST")

    assert prices.columns.tolist() == ["date", "close"]
    assert prices["date"].tolist() == [pd.Timestamp("2026-01-05"), pd.Timestamp("2026-01-06")]
    assert prices["close"].tolist() == [10.0, 11.0]


def test_duplicate_date_keeps_last_close():
    raw = make_raw(["2026-01-05", "2026-01-05"], [10.0, 12.0])

    assert normalize_prices(raw, "TEST")["close"].tolist() == [12.0]


def test_duplicate_date_with_missing_last_close_keeps_valid_value():
    raw = make_raw(["2026-01-05", "2026-01-05"], [10.0, None])

    assert normalize_prices(raw, "TEST")["close"].tolist() == [10.0]


def test_missing_close_is_kept():
    raw = make_raw(["2026-01-05", "2026-01-06"], [10.0, None])

    prices = normalize_prices(raw, "TEST")

    assert len(prices) == 2
    assert prices["close"].isna().sum() == 1


@pytest.mark.parametrize("raw", [None, pd.DataFrame(), pd.DataFrame({"Open": [1.0]})])
def test_empty_response_raises(raw):
    with pytest.raises(ValueError, match="Aucune donnée reçue pour TEST"):
        normalize_prices(raw, "TEST")


def test_only_missing_closes_raises():
    raw = make_raw(["2026-01-05"], [float("nan")])

    with pytest.raises(ValueError, match="Aucune clôture"):
        normalize_prices(raw, "TEST")
