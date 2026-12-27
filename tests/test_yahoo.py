import pandas as pd
import pytest

from data import yahoo


class FakeTicker:
    """Remplace yfinance.Ticker : aucun appel réseau dans les tests."""

    calls = []

    def __init__(self, ticker):
        self.ticker = ticker

    def history(self, **options):
        self.calls.append((self.ticker, options))
        if self.ticker == "PANNE":
            raise OSError("réseau coupé")
        if self.ticker == "VIDE":
            return pd.DataFrame()
        index = pd.DatetimeIndex(["2026-01-05", "2026-01-06"], tz="Europe/Paris")
        return pd.DataFrame({"Close": [10.0, 11.0]}, index=index)


@pytest.fixture(autouse=True)
def fake_yahoo(monkeypatch):
    monkeypatch.setattr(FakeTicker, "calls", [])
    monkeypatch.setattr(yahoo.yf, "Ticker", FakeTicker)


def test_fetch_all_requests_three_series_with_same_options():
    series = yahoo.fetch_all(period="6mo")

    assert list(series) == ["CAC 40", "STMicroelectronics", "Capgemini"]
    assert [ticker for ticker, _ in FakeTicker.calls] == ["^FCHI", "STMPA.PA", "CAP.PA"]
    for _, options in FakeTicker.calls:
        assert options == {"period": "6mo", "interval": "1d", "auto_adjust": True}
    for prices in series.values():
        assert prices["close"].tolist() == [10.0, 11.0]


def test_unknown_ticker_raises_clear_error():
    with pytest.raises(ValueError, match="Aucune donnée reçue pour VIDE"):
        yahoo.fetch_prices("VIDE")


def test_network_failure_raises_clear_error():
    with pytest.raises(ConnectionError, match="indisponible pour PANNE"):
        yahoo.fetch_prices("PANNE")
