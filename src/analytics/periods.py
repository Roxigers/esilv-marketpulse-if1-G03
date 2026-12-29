"""Filtrage des séries financières par période."""

import pandas as pd

PERIODS = {"1M": 1, "3M": 3, "6M": 6, "1Y": 12}


def filter_period(aligned, period):
    """Filtre les séries alignées selon la période sélectionnée.

    aligned : dictionnaire de séries triées sur les mêmes dates.
    period : période parmi 1M, 3M, 6M et 1Y.
    Retourne les séries filtrées.
    """
    if period not in PERIODS:
        raise ValueError("Période invalide")

    if not aligned or any(prices.empty for prices in aligned.values()):
        raise ValueError("Aucune donnée disponible")

    end_date = next(iter(aligned.values()))["date"].iloc[-1]
    start_date = end_date - pd.DateOffset(months=PERIODS[period])

    filtered = {}

    for name, prices in aligned.items():
        selected = prices[prices["date"].between(start_date, end_date)]

        if len(selected) < 2:
            raise ValueError("Données insuffisantes pour cette période")

        filtered[name] = selected.reset_index(drop=True)

    return filtered
