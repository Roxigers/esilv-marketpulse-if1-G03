"""Graphique comparatif du dashboard."""

import plotly.graph_objects as go

COLORS = ["#257de0", "#f47230", "#00b894"]


def base100_figure(normalized):
    """Trace une courbe par série.

    normalized : dictionnaire {nom: tableau avec les colonnes date et base100}.
    """
    figure = go.Figure()
    for (name, prices), color in zip(normalized.items(), COLORS, strict=True):
        figure.add_scatter(
            x=prices["date"],
            y=prices["base100"],
            name=name,
            mode="lines",
            line={"color": color, "width": 2},
            hovertemplate="%{y:.1f}",
        )

    figure.add_hline(y=100, line={"color": "#999999", "width": 1, "dash": "dot"})
    figure.update_layout(
        template="plotly_white",
        height=460,
        hovermode="x unified",
        legend={"orientation": "h", "y": 1.1},
        margin={"l": 60, "r": 20, "t": 40, "b": 40},
        separators=", ",
        yaxis_title="Indice (base 100 au premier jour)",
    )
    figure.update_xaxes(tickformat="%m/%Y", hoverformat="%d/%m/%Y")
    return figure
