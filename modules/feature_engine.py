import pandas as pd
from pathlib import Path


def build_features(trade):
    """
    Builds trade features based on all price action
    after the trade entry.
    """

    symbol = trade["symbol"]
    trade_day = str(pd.to_datetime(trade["trade_date"]).date())

    file = Path(f"data/candles/{symbol}_{trade_day}.parquet")

    if not file.exists():
        return {}

    candles = pd.read_parquet(file)

    candles["date"] = (
        pd.to_datetime(candles["date"])
        .dt.tz_localize(None)
    )

    entry_time = pd.to_datetime(trade["entry_time"])

    after_entry = candles[
        candles["date"] >= entry_time
    ]

    if after_entry.empty:
        return {}

    entry_price = float(trade["entry_price"])
    exit_price = float(trade["exit_price"])

    day_high = after_entry["high"].max()
    day_low = after_entry["low"].min()
    day_close = after_entry.iloc[-1]["close"]

    mfe = ((day_high - entry_price) / entry_price) * 100
    mae = ((day_low - entry_price) / entry_price) * 100

    hold_to_close = (
        (day_close - entry_price)
        / entry_price
    ) * 100

    hold_to_high = (
        (day_high - entry_price)
        / entry_price
    ) * 100

    hold_to_low = (
        (day_low - entry_price)
        / entry_price
    ) * 100

    available_move = day_high - entry_price
    captured_move = exit_price - entry_price

    if available_move > 0:
        exit_efficiency = (
            captured_move / available_move
        ) * 100
    else:
        exit_efficiency = 0

    return {

        "DayHighAfterEntry": round(day_high, 2),
        "DayLowAfterEntry": round(day_low, 2),
        "DayClose": round(day_close, 2),

        "MFE": round(mfe, 2),
        "MAE": round(mae, 2),

        "HoldToClosePct": round(hold_to_close, 2),
        "HoldToHighPct": round(hold_to_high, 2),
        "HoldToLowPct": round(hold_to_low, 2),

        "ExitEfficiency": round(exit_efficiency, 2)

    }