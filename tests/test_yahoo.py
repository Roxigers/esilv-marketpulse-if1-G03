import pandas as pd
import pytest

from data import yahoo


class FakeTicker:
    """Remplace yfinance.Ticker pour ne pas appeler Yahoo."""

    def __init__(self, ticker):
        self.ticker = ticker

    def history(self, period, interval, auto_adjust):
        assert auto_adjust
        if self.ticker == "PANNE":
            raise OSError("réseau coupé")
        if self.ticker == "VIDE":
            return pd.DataFrame()
        return pd.DataFrame({"Close": [10.0, 11.0]}, index=["2026-01-05", "2026-01-06"])


@pytest.fixture(autouse=True)
def fake_yahoo(monkeypatch):
    monkeypatch.setattr(yahoo.yf, "Ticker", FakeTicker)


def test_fetch_all():
    series = yahoo.fetch_all()

    assert list(series) == ["CAC 40", "STMicroelectronics", "Capgemini"]
    for prices in series.values():
        assert prices["close"].tolist() == [10.0, 11.0]


def test_unknown_ticker():
    with pytest.raises(ValueError):
        yahoo.fetch_prices("VIDE")


def test_network_failure():
    with pytest.raises(ConnectionError):
        yahoo.fetch_prices("PANNE")
