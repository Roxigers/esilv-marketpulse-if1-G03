"""Calcul des performances financières et des écarts au benchmark."""

import pandas as pd


def calculate_performance(prices):
    """Calcule la performance cumulée sur la période.

    prices : tableau avec les colonnes date et close.
    Retourne la performance en pourcentage.
    """
    if len(prices) < 2:
        raise ValueError("Au moins deux prix sont nécessaires")

    initial_price = prices["close"].iloc[0]
    final_price = prices["close"].iloc[-1]

    if pd.isna(initial_price) or pd.isna(final_price):
        raise ValueError("Le prix initial ou final est manquant")

    if initial_price == 0:
        raise ValueError("Le prix initial ne peut pas être nul")

    return (final_price / initial_price - 1) * 100


def calculate_performance_gap(asset_performance, benchmark_performance):
    """Calcule l'écart de performance par rapport au benchmark.

    Les performances sont exprimées en pourcentage.
    Retourne l'écart en points de pourcentage.
    """
    return asset_performance - benchmark_performance
