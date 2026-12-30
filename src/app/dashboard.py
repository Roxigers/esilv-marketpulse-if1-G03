"""Dashboard Dash comparant deux actions au CAC 40."""

import plotly.graph_objects as go
from dash import Dash, Input, Output, dcc, html

from analytics.alignment import align_series
from analytics.base100 import normalize_base100
from analytics.performance import calculate_performance, calculate_performance_gap
from analytics.periods import filter_period
from data.yahoo import INSTRUMENTS, fetch_all

BENCHMARK = "CAC 40"


def base100_figure(aligned):
    """Trace les séries alignées en base 100."""
    figure = go.Figure()
    for name, prices in aligned.items():
        normalized = normalize_base100(prices)
        figure.add_scatter(x=normalized["date"], y=normalized["base100"], name=name)
    figure.update_layout(yaxis_title="Base 100")
    return figure


def kpi_table(aligned):
    """Tableau des performances et des écarts face à l'indice."""
    benchmark = calculate_performance(aligned[BENCHMARK])
    rows = [html.Tr([html.Th("Série"), html.Th("Performance (%)"), html.Th("Écart (points)")])]
    for name, prices in aligned.items():
        performance = calculate_performance(prices)
        gap = "-"
        if name != BENCHMARK:
            gap = f"{calculate_performance_gap(performance, benchmark):+.2f}"
        cells = [f"{name} ({INSTRUMENTS[name]})", f"{performance:+.2f}", gap]
        rows.append(html.Tr([html.Td(cell) for cell in cells]))
    return html.Table(rows, style={"textAlign": "left"})


def dashboard_content(aligned, period):
    """Actualise les indicateurs et le graphique selon la période."""
    try:
        filtered = filter_period(aligned, period)
        table = kpi_table(filtered)
        figure = base100_figure(filtered)
    except ValueError as error:
        return html.P(f"Données indisponibles : {error}")

    dates = filtered[BENCHMARK]["date"]
    period_text = f"Du {dates.iloc[0]:%d/%m/%Y} au {dates.iloc[-1]:%d/%m/%Y}"

    return html.Div(
        [
            html.P(f"{period_text}, données quotidiennes"),
            table,
            dcc.Graph(figure=figure),
        ]
    )


def page_layout(load_series):
    """Construit le dashboard avec un sélecteur de période."""
    title = html.H1("MarketPulse")

    try:
        aligned, removed = align_series(load_series())
    except (ConnectionError, ValueError) as error:
        return html.Div([title, html.P(f"Données indisponibles : {error}")])

    removed_text = ", ".join(f"{name} {count}" for name, count in removed.items())

    return html.Div(
        [
            title,
            html.Label("Période"),
            dcc.RadioItems(
                id="period-selector",
                options=[
                    {"label": "1 mois", "value": "1M"},
                    {"label": "3 mois", "value": "3M"},
                    {"label": "6 mois", "value": "6M"},
                    {"label": "1 an", "value": "1Y"},
                ],
                value="1Y",
                inline=True,
                labelStyle={"marginRight": "20px"},
            ),
            html.Div(
                dashboard_content(aligned, "1Y"),
                id="dashboard-content",
            ),
            html.P(f"Dates retirées à l'alignement : {removed_text}"),
            html.P(
                "Source : Yahoo Finance. Les cours des actions sont ajustés des dividendes ; "
                "le CAC 40 ne les prend pas en compte."
            ),
        ],
        style={"fontFamily": "Arial", "margin": "20px"},
    )


def create_app(load_series=fetch_all):
    app = Dash(__name__, title="MarketPulse")
    app.layout = lambda: page_layout(load_series)

    @app.callback(
        Output("dashboard-content", "children"),
        Input("period-selector", "value"),
        prevent_initial_call=True,
    )
    def update_dashboard(period):
        try:
            aligned, _ = align_series(load_series())
            return dashboard_content(aligned, period)
        except (ConnectionError, ValueError) as error:
            return html.P(f"Données indisponibles : {error}")

    return app


if __name__ == "__main__":
    create_app().run()
