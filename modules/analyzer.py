import pandas as pd
from pathlib import Path

def analyze_trade(symbol, trade_day, entry_time, entry_price):

    file = Path(f"data/candles/{symbol}_{trade_day}.parquet")

    if not file.exists():
        return None

    df = pd.read_parquet(file)

    df["date"] = pd.to_datetime(df["date"])

    entry_time = pd.to_datetime(entry_time)

    end_time = entry_time + pd.Timedelta(hours=2)

    df = df[
        (df["date"] >= entry_time) &
        (df["date"] <= end_time)
    ]

    if df.empty:
        return None

    high = df["high"].max()
    low = df["low"].min()

    gain = ((high-entry_price)/entry_price)*100

    drawdown = ((low-entry_price)/entry_price)*100

    return {
        "First2HHigh": high,
        "First2HLow": low,
        "GainPct": round(gain,2),
        "DrawdownPct": round(drawdown,2)
    }