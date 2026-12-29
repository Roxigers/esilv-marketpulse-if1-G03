import pandas as pd
import pytest

from analytics.performance import calculate_performance, calculate_performance_gap


def test_positive_performance():
    prices = pd.DataFrame({"close": [100.0, 110.0, 120.0]})

    assert calculate_performance(prices) == pytest.approx(20.0)


def test_negative_performance():
    prices = pd.DataFrame({"close": [200.0, 180.0, 150.0]})

    assert calculate_performance(prices) == pytest.approx(-25.0)


def test_not_enough_prices():
    prices = pd.DataFrame({"close": [100.0]})

    with pytest.raises(ValueError):
        calculate_performance(prices)


def test_zero_initial_price():
    prices = pd.DataFrame({"close": [0.0, 100.0]})

    with pytest.raises(ValueError):
        calculate_performance(prices)


def test_outperformance():
    assert calculate_performance_gap(15.0, 10.0) == pytest.approx(5.0)


def test_underperformance():
    assert calculate_performance_gap(8.0, 12.0) == pytest.approx(-4.0)


def test_negative_performance_gap():
    assert calculate_performance_gap(-5.0, -10.0) == pytest.approx(5.0)


def test_missing_initial_price():
    prices = pd.DataFrame({"close": [None, 120.0]})

    with pytest.raises(ValueError, match="prix initial ou final est manquant"):
        calculate_performance(prices)


def test_missing_final_price():
    prices = pd.DataFrame({"close": [100.0, None]})

    with pytest.raises(ValueError, match="prix initial ou final est manquant"):
        calculate_performance(prices)
