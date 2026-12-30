import pandas as pd
import pytest

from analytics.performance import calculate_performance


def test_positive_performance():
    prices = pd.DataFrame({"close": [100.0, 110.0, 120.0]})

    assert calculate_performance(prices) == pytest.approx(20.0)


def test_negative_performance():
    prices = pd.DataFrame({"close": [200.0, 180.0, 150.0]})

    assert calculate_performance(prices) == pytest.approx(-25.0)
