import pandas as pd
import pytest

from app.dashboard import comparison_view, create_app, page_layout
from app.figures import base100_figure


def make_prices(closes):
    dates = pd.date_range("2026-01-05", periods=len(closes))
    return pd.DataFrame({"date": dates, "close": closes})


@pytest.fixture
def series():
    return {
        "CAC 40": make_prices([8000.0, 8400.0, 8800.0]),
        "STMicroelectronics": make_prices([20.0, 21.0, 25.0]),
        "Capgemini": make_prices([150.0, 140.0, 135.0]),
    }


def test_kpis_match_manual_calculations(series):
    page = str(comparison_view(series))

    # +10 % pour l'indice, +25 % et -10 % pour les actions.
    for text in ["+10,00 %", "+25,00 %", "-10,00 %", "+15,00 points", "-20,00 points"]:
        assert text in page


def test_page_shows_period_frequency_and_source(series):
    page = str(comparison_view(series))

    for text in ["Du 05/01/2026 au 07/01/2026", "quotidiennes", "Yahoo Finance", "^FCHI"]:
        assert text in page


def test_removed_dates_are_reported(series):
    series["Capgemini"] = series["Capgemini"].drop(index=1)

    page = str(comparison_view(series))

    assert "CAC 40 1, STMicroelectronics 1, Capgemini 0" in page


def test_figure_has_three_named_curves():
    normalized = {
        name: make_prices([1.0, 2.0]).assign(base100=[100.0, 200.0]) for name in ["A", "B", "C"]
    }

    figure = base100_figure(normalized)

    assert [curve.name for curve in figure.data] == ["A", "B", "C"]
    assert all(curve.y[0] == 100 for curve in figure.data)


@pytest.mark.parametrize("error", [ConnectionError("Yahoo coupé"), ValueError("Série vide")])
def test_unavailable_data_shows_message(error):
    def failing_load():
        raise error

    page = str(page_layout(failing_load))

    assert f"Données indisponibles : {error}" in page


def test_app_starts_without_network(series):
    app = create_app(lambda: series)

    response = app.server.test_client().get("/_dash-layout")

    assert response.status_code == 200
    assert "STMicroelectronics" in response.get_data(as_text=True)
