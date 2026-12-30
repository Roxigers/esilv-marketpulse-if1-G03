"""Dashboard Dash comparant deux actions au CAC 40."""

from functools import cache

import plotly.graph_objects as go
from dash import Dash, Input, Output, dcc, html

from analytics.alignment import align_series
from analytics.base100 import normalize_base100
from analytics.metrics import calculate_returns
from analytics.performance import calculate_performance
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
    """Tableau des performances, des écarts face à l'indice et des rendements."""
    titles = ["Série", "Performance (%)", "Écart (points)", "Rendement moyen par jour (%)"]
    rows = [html.Tr([html.Th(title) for title in titles])]
    benchmark = calculate_performance(aligned[BENCHMARK])
    for name, prices in aligned.items():
        performance = calculate_performance(prices)
        gap = "-" if name == BENCHMARK else f"{performance - benchmark:+.2f}"
        daily = calculate_returns(prices)["return"].mean() * 100
        cells = [f"{name} ({INSTRUMENTS[name]})", f"{performance:+.2f}", gap, f"{daily:+.2f}"]
        rows.append(html.Tr([html.Td(cell) for cell in cells]))
    return html.Table(rows, style={"textAlign": "left"})


def dashboard_content(series, period):
    """Affiche les dates, le tableau et le graphique pour une période."""
    aligned, removed = align_series(series)
    filtered = filter_period(aligned, period)
    dates = filtered[BENCHMARK]["date"]
    removed_text = ", ".join(f"{name} : {count}" for name, count in removed.items())
    return html.Div(
        [
            html.P(f"Du {dates.min():%d/%m/%Y} au {dates.max():%d/%m/%Y}, données quotidiennes"),
            kpi_table(filtered),
            dcc.Graph(figure=base100_figure(filtered)),
            html.P(f"Dates retirées à l'alignement (sur 1 an) : {removed_text}"),
        ]
    )


app = Dash(__name__, title="MarketPulse")
app.layout = html.Div(
    [
        html.H1("MarketPulse"),
        html.Label("Période"),
        dcc.RadioItems(
            id="period",
            options={"1M": "1 mois", "3M": "3 mois", "6M": "6 mois", "1Y": "1 an"},
            value="1Y",
            inline=True,
        ),
        html.Div("Chargement…", id="content"),
        html.P(
            "Source : Yahoo Finance. Les cours des actions sont ajustés des dividendes ; "
            "le CAC 40 ne les prend pas en compte."
        ),
    ],
    style={"fontFamily": "Arial", "margin": "20px"},
)


@cache
def load_series():
    """Télécharge les cours une seule fois, puis les garde en mémoire."""
    return fetch_all()


@app.callback(Output("content", "children"), Input("period", "value"))
def update_content(period):
    """Appelée à l'ouverture de la page et à chaque changement de période."""
    try:
        return dashboard_content(load_series(), period)
    except (ConnectionError, ValueError) as error:
        return html.P(f"Données indisponibles : {error}")


if __name__ == "__main__":
    app.run()
