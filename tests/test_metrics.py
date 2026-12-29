import pandas as pd
import pytest

from analytics.metrics import calculate_returns


def test_calculate_returns():
    prices = pd.DataFrame(
        {
            "date": ["2026-01-05", "2026-01-06", "2026-01-07"],
            "close": [100.0, 110.0, 99.0],
        }
    )

    result = calculate_returns(prices)

    assert pd.isna(result["return"].iloc[0])
    assert result["return"].iloc[1] == pytest.approx(0.10)
    assert result["return"].iloc[2] == pytest.approx(-0.10)


def test_not_enough_prices():
    prices = pd.DataFrame({"date": ["2026-01-05"], "close": [100.0]})

    with pytest.raises(ValueError):
        calculate_returns(prices)


def test_empty_prices():
    prices = pd.DataFrame(columns=["date", "close"])

    with pytest.raises(ValueError):
        calculate_returns(prices)


def test_missing_price():
    prices = pd.DataFrame(
        {
            "date": ["2026-01-05", "2026-01-06", "2026-01-07", "2026-01-08"],
            "close": [100.0, None, 110.0, 121.0],
        }
    )

    result = calculate_returns(prices)

    assert pd.isna(result["return"].iloc[1])
    assert pd.isna(result["return"].iloc[2])
    assert result["return"].iloc[3] == pytest.approx(0.10)
