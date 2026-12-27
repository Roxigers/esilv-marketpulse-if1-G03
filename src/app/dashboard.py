"""Dashboard Dash comparant deux actions au CAC 40."""

import plotly.graph_objects as go
from dash import Dash, dcc, html

from analytics.alignment import align_series
from analytics.base100 import normalize_base100
from analytics.performance import calculate_performance, calculate_performance_gap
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


def page_layout(load_series):
    """Construit la page, ou un message si les données manquent."""
    title = html.H1("MarketPulse")
    try:
        aligned, removed = align_series(load_series())
        table = kpi_table(aligned)
        figure = base100_figure(aligned)
    except (ConnectionError, ValueError) as error:
        return html.Div([title, html.P(f"Données indisponibles : {error}")])

    dates = aligned[BENCHMARK]["date"]
    period = f"Du {dates.iloc[0]:%d/%m/%Y} au {dates.iloc[-1]:%d/%m/%Y}, données quotidiennes"
    removed_text = ", ".join(f"{name} {count}" for name, count in removed.items())
    return html.Div(
        [
            title,
            html.P(period),
            table,
            dcc.Graph(figure=figure),
            html.P(f"Dates retirées à l'alignement : {removed_text}"),
            html.P("Source : Yahoo Finance. Actions ajustées des dividendes, pas le CAC 40."),
        ],
        style={"fontFamily": "Arial", "margin": "20px"},
    )


def create_app(load_series=fetch_all):
    app = Dash(__name__, title="MarketPulse")
    # Une fonction : les données sont relues à chaque chargement de la page.
    app.layout = lambda: page_layout(load_series)
    return app


if __name__ == "__main__":
    create_app().run()
