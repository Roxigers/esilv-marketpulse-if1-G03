"""Normalisation des séries de prix en base 100."""


def normalize_base100(prices):
    """Normalise les prix en base 100.

    prices : tableau avec les colonnes date et close.
    Retourne une copie du tableau avec une colonne base100.
    """
    initial_price = prices["close"].iloc[0]
    normalized = prices.copy()
    normalized["base100"] = normalized["close"] / initial_price * 100

    return normalized
