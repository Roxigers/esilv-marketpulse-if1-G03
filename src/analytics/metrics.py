"""Calcul des indicateurs financiers de MarketPulse."""


def calculate_returns(prices):
    """Calcule les rendements journaliers simples.

    prices : tableau avec les colonnes date et close.
    Retourne une copie du tableau avec une colonne return.
    """
    if len(prices) < 2:
        raise ValueError("Au moins deux prix sont nécessaires")

    returns = prices.copy()
    returns["return"] = returns["close"].pct_change(fill_method=None)

    return returns
