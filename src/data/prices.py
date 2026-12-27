"""Format commun des séries de cours."""

import pandas as pd


def normalize_prices(raw, ticker):
    """Transforme une réponse Yahoo en tableau avec les colonnes date et close.

    Les clôtures manquantes sont conservées : align_series les retire et les compte.
    """
    if raw is None or raw.empty or "Close" not in raw.columns:
        raise ValueError(f"Aucune donnée reçue pour {ticker}")

    # On garde le jour de cotation local, sans heure ni fuseau.
    dates = pd.to_datetime(raw.index).tz_localize(None).normalize()
    prices = pd.DataFrame({"date": dates, "close": raw["Close"].to_numpy(dtype=float)})
    # Pour une date en double, last() garde la dernière clôture non vide et trie les dates.
    prices = prices.groupby("date", as_index=False)["close"].last()

    if prices["close"].isna().all():
        raise ValueError(f"Aucune clôture disponible pour {ticker}")

    return prices
