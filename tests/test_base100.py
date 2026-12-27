import pandas as pd
import pytest

from analytics.base100 import normalize_base100


def test_normalize_base100():
    prices = pd.DataFrame(
        {
            "date": ["2026-01-05", "2026-01-06", "2026-01-07"],
            "close": [200.0, 220.0, 180.0],
        }
    )

    result = normalize_base100(prices)

    assert result["base100"].tolist() == pytest.approx([100.0, 110.0, 90.0])


def test_empty_prices():
    prices = pd.DataFrame(columns=["date", "close"])

    with pytest.raises(ValueError):
        normalize_base100(prices)


def test_zero_initial_price():
    prices = pd.DataFrame(
        {
            "date": ["2026-01-05", "2026-01-06"],
            "close": [0.0, 100.0],
        }
    )

    with pytest.raises(ValueError):
        normalize_base100(prices)


def test_missing_initial_price():
    prices = pd.DataFrame(
        {
            "date": ["2026-01-05", "2026-01-06"],
            "close": [None, 110.0],
        }
    )

    with pytest.raises(ValueError, match="prix initial est manquant"):
        normalize_base100(prices)
