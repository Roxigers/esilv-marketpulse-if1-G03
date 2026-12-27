"""Alignement de plusieurs séries de cours sur leurs dates communes."""


def align_series(series):
    """Garde les dates présentes dans toutes les séries.

    series : dictionnaire {nom: tableau avec les colonnes date et close}.
    Retourne les séries alignées et le nombre de dates retirées pour chacune.
    """
    if not series:
        raise ValueError("Aucune série à aligner")

    date_sets = [set(prices.dropna(subset=["close"])["date"]) for prices in series.values()]
    common_dates = set.intersection(*date_sets)
    if not common_dates:
        raise ValueError("Aucune date commune entre les séries")

    aligned = {}
    removed = {}
    for name, prices in series.items():
        kept = prices[prices["date"].isin(common_dates)]
        aligned[name] = kept.sort_values("date").reset_index(drop=True)
        removed[name] = len(prices) - len(kept)

    return aligned, removed
