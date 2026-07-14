import pandas as pd
from pathlib import Path


def entry_quality(trade):

    symbol = trade["symbol"]
    trade_day = str(pd.to_datetime(trade["trade_date"]).date())

    file = Path(f"data/candles/{symbol}_{trade_day}.parquet")

    if not file.exists():
        return {}

    df = pd.read_parquet(file)

    df["date"] = pd.to_datetime(df["date"]).dt.tz_localize(None)

    entry_time = pd.to_datetime(trade["entry_time"])

    after = df[df["date"] >= entry_time]

    before = df[df["date"] < entry_time]

    if before.empty or after.empty:
        return {}

    day_open = df.iloc[0]["open"]

    entry = trade["entry_price"]

    high_before = before["high"].max()

    low_before = before["low"].min()

    return {

        "EntryVsOpenPct":
        round(((entry-day_open)/day_open)*100,2),

        "HighBeforeEntry":
        high_before,

        "LowBeforeEntry":
        low_before,

        "EntryDistanceFromHigh":
        round(((high_before-entry)/entry)*100,2),

        "EntryDistanceFromLow":
        round(((entry-low_before)/entry)*100,2)

    }