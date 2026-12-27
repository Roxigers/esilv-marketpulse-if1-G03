"""Dashboard Dash comparant deux actions au CAC 40."""

from dash import Dash, dcc, html

from analytics.alignment import align_series
from analytics.base100 import normalize_base100
from analytics.performance import calculate_performance, calculate_performance_gap
from app.figures import base100_figure
from data.yahoo import INSTRUMENTS, fetch_all

BENCHMARK = "CAC 40"

PAGE_STYLE = {"maxWidth": "1100px", "margin": "0 auto", "padding": "24px", "fontFamily": "Arial"}
CARD_STYLE = {
    "flex": "1 1 200px",
    "boxSizing": "border-box",
    "border": "1px solid #dddddd",
    "borderRadius": "8px",
}


def format_number(value, unit):
    return f"{value:+.2f} {unit}".replace(".", ",")


def kpi_card(name, performance, gap=None):
    """Carte d'une série : performance, et écart au CAC 40 pour les actions."""
    detail = "Indice de référence"
    if gap is not None:
        detail = f"Écart face au {BENCHMARK} : {format_number(gap, 'points')}"
    return html.Div(
        [
            html.Div(f"{name} ({INSTRUMENTS[name]})"),
            html.Div(format_number(performance, "%"), style={"fontSize": "28px"}),
            html.Div(detail, style={"color": "#666666"}),
        ],
        style={**CARD_STYLE, "padding": "16px"},
    )


def comparison_view(series):
    """Construit les KPI, le graphique et la source à partir des cours bruts."""
    aligned, removed = align_series(series)
    performances = {name: calculate_performance(prices) for name, prices in aligned.items()}
    benchmark = performances[BENCHMARK]

    cards = [
        kpi_card(
            name,
            performance,
            None if name == BENCHMARK else calculate_performance_gap(performance, benchmark),
        )
        for name, performance in performances.items()
    ]
    normalized = {name: normalize_base100(prices) for name, prices in aligned.items()}

    dates = aligned[BENCHMARK]["date"]
    period = f"Du {dates.iloc[0]:%d/%m/%Y} au {dates.iloc[-1]:%d/%m/%Y}"
    removed_text = ", ".join(f"{name} {count}" for name, count in removed.items())

    return html.Div(
        [
            html.P(f"{period}, données quotidiennes, {len(dates)} dates communes."),
            html.Div(cards, style={"display": "flex", "flexWrap": "wrap", "gap": "16px"}),
            dcc.Graph(figure=base100_figure(normalized)),
            html.P(f"Source : Yahoo Finance. Dates retirées à l'alignement : {removed_text}."),
            html.P(
                "Les actions sont ajustées des dividendes, alors que le CAC 40 est un indice "
                "de prix : la comparaison avantage légèrement les actions."
            ),
        ]
    )


def page_layout(load_series):
    """Page complète, avec un message explicite si les données manquent."""
    try:
        content = comparison_view(load_series())
    except (ConnectionError, ValueError) as error:
        content = html.P(
            f"Données indisponibles : {error}. Rechargez la page pour réessayer.",
            role="alert",
            style={"color": "#b00020"},
        )
    return html.Div(
        [html.H1("MarketPulse"), html.P("Deux actions technologiques face au CAC 40"), content],
        style=PAGE_STYLE,
    )


def create_app(load_series=fetch_all):
    app = Dash(__name__, title="MarketPulse")
    # Une fonction : les données sont relues à chaque chargement de la page.
    app.layout = lambda: page_layout(load_series)
    return app


if __name__ == "__main__":
    create_app().run()
