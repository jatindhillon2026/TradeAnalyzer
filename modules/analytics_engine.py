import pandas as pd
from pathlib import Path


def analyze_trade(trade):
    """
    Analyze price behaviour between entry and exit.

    Returns:
        dict containing analytics for the trade
        or {} if minute data is unavailable.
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
    exit_time = pd.to_datetime(trade["exit_time"])

    entry_price = float(trade["entry_price"])

    # ----------------------------
    # During Trade
    # ----------------------------

    trade_data = candles[
        (candles["date"] >= entry_time)
        &
        (candles["date"] <= exit_time)
    ]

    if trade_data.empty:
        return {}

    # ----------------------------
    # First 5 Minutes
    # ----------------------------

    first5 = candles[
        (candles["date"] >= entry_time)
        &
        (candles["date"] <= entry_time + pd.Timedelta(minutes=5))
    ]

    # ----------------------------
    # First 15 Minutes
    # ----------------------------

    first15 = candles[
        (candles["date"] >= entry_time)
        &
        (candles["date"] <= entry_time + pd.Timedelta(minutes=15))
    ]

    # ----------------------------
    # First Hour
    # ----------------------------

    first1h = candles[
        (candles["date"] >= entry_time)
        &
        (candles["date"] <= entry_time + pd.Timedelta(hours=1))
    ]

    # ----------------------------
    # First 2 Hours
    # ----------------------------

    first2h = candles[
        (candles["date"] >= entry_time)
        &
        (candles["date"] <= entry_time + pd.Timedelta(hours=2))
    ]

    trade_high = trade_data["high"].max()
    trade_low = trade_data["low"].min()

    result = {

        # During Trade

        "TradeHigh": trade_high,
        "TradeLow": trade_low,

        "MaxGainPct": round(
            ((trade_high - entry_price) / entry_price) * 100,
            2
        ),

        "MaxDrawdownPct": round(
            ((trade_low - entry_price) / entry_price) * 100,
            2
        )
    }

    if not first5.empty:

        result["First5High"] = first5["high"].max()
        result["First5Low"] = first5["low"].min()

    if not first15.empty:

        result["First15High"] = first15["high"].max()
        result["First15Low"] = first15["low"].min()

    if not first1h.empty:

        result["First1HHigh"] = first1h["high"].max()
        result["First1HLow"] = first1h["low"].min()

    if not first2h.empty:

        result["First2HHigh"] = first2h["high"].max()
        result["First2HLow"] = first2h["low"].min()

    return result