import pandas as pd
import pytest

from app.dashboard import base100_figure, create_app, dashboard_content, page_layout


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
    page = str(page_layout(lambda: series))

    # +10 % pour l'indice, +25 % et -10 % pour les actions.
    for text in ["'+10.00'", "'+25.00'", "'-10.00'", "'+15.00'", "'-20.00'"]:
        assert text in page


def test_page_shows_period_frequency_and_source(series):
    page = str(page_layout(lambda: series))

    for text in ["Du 05/01/2026 au 07/01/2026", "quotidiennes", "Yahoo Finance", "^FCHI"]:
        assert text in page


def test_removed_dates_are_reported(series):
    series["Capgemini"] = series["Capgemini"].drop(index=1)

    page = str(page_layout(lambda: series))

    assert "CAC 40 1, STMicroelectronics 1, Capgemini 0" in page


def test_figure_has_three_curves_starting_at_100(series):
    figure = base100_figure(series)

    assert [curve.name for curve in figure.data] == list(series)
    assert all(curve.y[0] == 100 for curve in figure.data)


@pytest.mark.parametrize("error", [ConnectionError("Yahoo coupé"), ValueError("Série vide")])
def test_unavailable_data_shows_message(error):
    def failing_load():
        raise error

    assert f"Données indisponibles : {error}" in str(page_layout(failing_load))


def test_app_starts_without_network(series):
    app = create_app(lambda: series)

    response = app.server.test_client().get("/_dash-layout")

    assert response.status_code == 200
    assert "STMicroelectronics" in response.get_data(as_text=True)


def test_period_selector_exists(series):
    page = str(page_layout(lambda: series))

    assert "period-selector" in page

    for period in ["1M", "3M", "6M", "1Y"]:
        assert period in page


def test_dashboard_updates_period(series):
    dates = pd.to_datetime(["2025-01-01", "2025-12-15", "2026-01-01"])

    for prices in series.values():
        prices["date"] = dates

    result = str(dashboard_content(series, "1M"))

    assert "15/12/2025" in result
    assert "01/01/2026" in result
    assert "+4.76" in result


def test_dashboard_insufficient_data(series):
    short_series = {name: prices.tail(1) for name, prices in series.items()}

    result = str(dashboard_content(short_series, "1M"))

    assert "Données insuffisantes" in result


def test_dashboard_callback_registered(series):
    app = create_app(lambda: series)

    assert "dashboard-content.children" in app.callback_map
