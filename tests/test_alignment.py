import pandas as pd
import pytest

from analytics.alignment import align_series


def make_prices(rows):
    return pd.DataFrame(rows, columns=["date", "close"])


def test_keeps_only_dates_common_to_three_series():
    series = {
        "A": make_prices([("2026-01-05", 1.0), ("2026-01-06", 2.0), ("2026-01-07", 3.0)]),
        "B": make_prices([("2026-01-06", 4.0), ("2026-01-07", 5.0)]),
        "C": make_prices([("2026-01-07", 6.0), ("2026-01-06", 7.0)]),
    }

    aligned, removed = align_series(series)

    for prices in aligned.values():
        assert prices["date"].tolist() == ["2026-01-06", "2026-01-07"]
    assert aligned["C"]["close"].tolist() == [7.0, 6.0]
    assert removed == {"A": 1, "B": 0, "C": 0}


def test_missing_close_removes_the_date_everywhere():
    series = {
        "A": make_prices([("2026-01-05", 1.0), ("2026-01-06", None)]),
        "B": make_prices([("2026-01-05", 2.0), ("2026-01-06", 3.0)]),
    }

    aligned, removed = align_series(series)

    assert aligned["B"]["date"].tolist() == ["2026-01-05"]
    assert removed == {"A": 1, "B": 1}


def test_no_common_date_raises():
    series = {
        "A": make_prices([("2026-01-05", 1.0)]),
        "B": make_prices([("2026-01-06", 2.0)]),
    }

    with pytest.raises(ValueError, match="date commune"):
        align_series(series)


def test_no_series_raises():
    with pytest.raises(ValueError):
        align_series({})


def test_duplicate_date_keeps_last_valid_close():
    series = {
        "A": make_prices([("2026-01-05", 1.0), ("2026-01-05", 2.0), ("2026-01-05", None)]),
        "B": make_prices([("2026-01-05", 3.0)]),
    }

    aligned, removed = align_series(series)

    assert aligned["A"]["date"].tolist() == ["2026-01-05"]
    assert aligned["A"]["close"].tolist() == [2.0]
    assert removed == {"A": 2, "B": 0}
