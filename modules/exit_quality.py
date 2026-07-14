import pandas as pd
from pathlib import Path


def exit_quality(trade):

    symbol = trade["symbol"]
    trade_day = str(pd.to_datetime(trade["trade_date"]).date())

    file = Path(f"data/candles/{symbol}_{trade_day}.parquet")

    if not file.exists():
        return {}

    candles = pd.read_parquet(file)

    candles["date"] = pd.to_datetime(
        candles["date"]
    ).dt.tz_localize(None)

    entry_time = pd.to_datetime(trade["entry_time"])

    after = candles[candles["date"] >= entry_time]

    if after.empty:
        return {}

    entry = float(trade["entry_price"])
    exit_price = float(trade["exit_price"])

    day_high = after["high"].max()
    day_low = after["low"].min()
    close = after.iloc[-1]["close"]

    max_possible = day_high - entry

    captured = exit_price - entry

    if max_possible <= 0:
        efficiency = 0
    else:
        efficiency = captured / max_possible * 100

    hold_close = (
        (close - entry)
        / entry
    ) * 100

    hold_high = (
        (day_high - entry)
        / entry
    ) * 100

    hold_low = (
        (day_low - entry)
        / entry
    ) * 100

    return {

        "DayClose": round(close,2),

        "HoldToClosePct": round(hold_close,2),

        "HoldToHighPct": round(hold_high,2),

        "HoldToLowPct": round(hold_low,2),

        "ExitEfficiency": round(efficiency,2)

    }