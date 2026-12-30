import pandas as pd
import pytest

from app import dashboard


@pytest.fixture
def series():
    dates = pd.to_datetime(["2025-01-01", "2025-12-15", "2026-01-01"])
    return {
        "CAC 40": pd.DataFrame({"date": dates, "close": [8000.0, 8400.0, 8800.0]}),
        "STMicroelectronics": pd.DataFrame({"date": dates, "close": [20.0, 21.0, 25.0]}),
        "Capgemini": pd.DataFrame({"date": dates, "close": [150.0, 140.0, 135.0]}),
    }


def test_one_year(series):
    content = str(dashboard.dashboard_content(series, "1Y"))

    assert "Du 01/01/2025 au 01/01/2026" in content
    assert "Graph" in content
    # Performances : +10 %, +25 % et -10 %. Écarts : +15 et -20 points.
    for value in ["+10.00", "+25.00", "-10.00", "+15.00", "-20.00"]:
        assert value in content
    # Rendement moyen de STMicroelectronics : (5 % + 19,05 %) / 2.
    assert "+12.02" in content


def test_one_month(series):
    content = str(dashboard.dashboard_content(series, "1M"))

    assert "Du 15/12/2025 au 01/01/2026" in content
    assert "+19.05" in content


def test_curves_start_at_100(series):
    figure = dashboard.base100_figure(series)

    assert len(figure.data) == 3
    for curve in figure.data:
        assert curve.y[0] == 100


def test_message_when_yahoo_is_down(monkeypatch):
    def broken_fetch():
        raise ConnectionError("Yahoo coupé")

    monkeypatch.setattr(dashboard, "fetch_all", broken_fetch)

    assert "Données indisponibles : Yahoo coupé" in str(dashboard.update_content("1Y"))
