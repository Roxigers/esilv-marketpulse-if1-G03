"""Normalisation des séries de prix en base 100."""

import pandas as pd


def normalize_base100(prices):
    """Normalise les prix en base 100.

    prices : tableau avec les colonnes date et close.
    Retourne une copie du tableau avec une colonne base100.
    """
    if prices.empty:
        raise ValueError("Aucun prix disponible")

    initial_price = prices["close"].iloc[0]

    if pd.isna(initial_price):
        raise ValueError("Le prix initial est manquant")

    if initial_price == 0:
        raise ValueError("Le prix initial ne peut pas être nul")

    normalized = prices.copy()
    normalized["base100"] = normalized["close"] / initial_price * 100

    return normalized
