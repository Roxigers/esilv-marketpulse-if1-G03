"""Acquisition des cours quotidiens depuis Yahoo Finance."""

import yfinance as yf

from data.prices import normalize_prices

INSTRUMENTS = {
    "CAC 40": "^FCHI",
    "STMicroelectronics": "STMPA.PA",
    "Capgemini": "CAP.PA",
}


def fetch_prices(ticker, period="1y"):
    """Télécharge les clôtures quotidiennes d'un ticker, ajustées des dividendes et splits."""
    try:
        raw = yf.Ticker(ticker).history(period=period, interval="1d", auto_adjust=True)
    except Exception as error:
        raise ConnectionError(f"Yahoo Finance indisponible pour {ticker}") from error
    return normalize_prices(raw, ticker)


def fetch_all(period="1y"):
    """Retourne {nom: cours} pour l'indice et les deux actions, prêt pour align_series."""
    return {name: fetch_prices(ticker, period) for name, ticker in INSTRUMENTS.items()}
