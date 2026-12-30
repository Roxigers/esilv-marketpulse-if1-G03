"""Calcul des performances financières."""


def calculate_performance(prices):
    """Calcule la performance cumulée sur la période.

    prices : tableau avec les colonnes date et close.
    Retourne la performance en pourcentage.
    """
    initial_price = prices["close"].iloc[0]
    final_price = prices["close"].iloc[-1]
    return (final_price / initial_price - 1) * 100
