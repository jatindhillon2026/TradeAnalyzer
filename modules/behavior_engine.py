import pandas as pd
from pathlib import Path


def analyze_levels(symbol, trade_date, entry_time, levels):
    """
    Analyse how price behaves after trade entry
    with respect to Pivot/R1/R2/R3 levels.
    """

    file = Path(f"data/candles/{symbol}_{trade_date}.parquet")

    if not file.exists():
        return {}

    candles = pd.read_parquet(file)

    candles["date"] = (
        pd.to_datetime(candles["date"])
        .dt.tz_localize(None)
    )

    entry_time = pd.to_datetime(entry_time)

    candles = candles[
        candles["date"] >= entry_time
    ].copy()

    if candles.empty:
        return {}

    results = {}

    for level_name, level_value in levels.items():

        crossed = candles[
            candles["high"] >= level_value
        ]

        if crossed.empty:

            results[f"Hit_{level_name}"] = False
            results[f"Time_{level_name}"] = pd.NaT
            results[f"Minutes_{level_name}"] = None
            results[f"CloseAbove_{level_name}"] = False

            continue

        first_hit = crossed.iloc[0]

        first_hit_time = first_hit["date"]

        minutes = int(
            (first_hit_time - entry_time).total_seconds() / 60
        )

        after_hit = candles[
            candles["date"] >= first_hit_time
        ]

        highest_after = after_hit["high"].max()
        lowest_after = after_hit["low"].min()

        results[f"Hit_{level_name}"] = True
        results[f"Time_{level_name}"] = first_hit_time
        results[f"Minutes_{level_name}"] = minutes

        results[f"CloseAbove_{level_name}"] = (
            after_hit.iloc[-1]["close"] >= level_value
        )

        results[f"HighAfter_{level_name}"] = round(
            highest_after,
            2
        )

        results[f"LowAfter_{level_name}"] = round(
            lowest_after,
            2
        )

    return results