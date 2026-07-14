import pandas as pd
from pathlib import Path


def check_level(symbol, trade_date, entry_time, level):

    file = Path(f"data/candles/{symbol}_{trade_date}.parquet")

    if not file.exists():
        return False, None

    df = pd.read_parquet(file)

    df["date"] = (
        pd.to_datetime(df["date"])
        .dt.tz_localize(None)
    )

    entry_time = pd.to_datetime(entry_time)

    df = df[df["date"] >= entry_time]

    hit = df[df["high"] >= level]

    if hit.empty:
        return False, None

    return True, hit.iloc[0]["date"]