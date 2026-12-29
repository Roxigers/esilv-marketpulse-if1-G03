"""Alignement de plusieurs séries de cours sur leurs dates communes."""


def align_series(series):
    """Garde les dates valides présentes dans toutes les séries.

    Les doublons sont réduits à la dernière valeur de clôture non nulle.
    Retourne les séries alignées et le nombre de lignes retirées pour chacune.
    """
    if not series:
        raise ValueError("Aucune série à aligner")

    cleaned = {
        name: prices.dropna(subset=["close"]).drop_duplicates(subset="date", keep="last")
        for name, prices in series.items()
    }
    common_dates = set.intersection(*(set(prices["date"]) for prices in cleaned.values()))
    if not common_dates:
        raise ValueError("Aucune date commune entre les séries")

    aligned = {}
    removed = {}
    for name, prices in cleaned.items():
        kept = prices[prices["date"].isin(common_dates)]
        aligned[name] = kept.sort_values("date").reset_index(drop=True)
        removed[name] = len(series[name]) - len(kept)

    return aligned, removed
