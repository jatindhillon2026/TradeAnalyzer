import pandas as pd
from pathlib import Path


def calculate_pivots(high, low, close):
    """Classic Floor Pivot Calculation"""

    pivot = (high + low + close) / 3

    return {
        "Pivot": round(pivot, 2),
        "R1": round((2 * pivot) - low, 2),
        "S1": round((2 * pivot) - high, 2),
        "R2": round(pivot + (high - low), 2),
        "S2": round(pivot - (high - low), 2),
        "R3": round(high + 2 * (pivot - low), 2),
        "S3": round(low - 2 * (high - pivot), 2),
    }


def load_data(symbol, timeframe):
    """
    timeframe:
        daily
        weekly
        monthly
    """

    if timeframe == "monthly":

        daily = load_data(symbol, "daily")

        if daily is None:
            return None

        monthly = (
            daily
            .set_index("date")
            .resample("MS")
            .agg({
                "open": "first",
                "high": "max",
                "low": "min",
                "close": "last",
                "volume": "sum"
            })
            .dropna()
            .reset_index()
        )

        return monthly

    file = Path(f"data/{timeframe}/{symbol}.parquet")

    if not file.exists():
        return None

    df = pd.read_parquet(file)

    df["date"] = (
        pd.to_datetime(df["date"])
        .dt.tz_localize(None)
    )

    return df.sort_values("date")


def previous_candle(df, trade_date):

    trade_date = pd.to_datetime(trade_date)

    previous = df[df["date"] < trade_date]

    if previous.empty:
        return None

    return previous.iloc[-1]


def pivots_for(symbol, trade_date, timeframe):

    df = load_data(symbol, timeframe)

    if df is None:
        return {}

    candle = previous_candle(df, trade_date)

    if candle is None:
        return {}

    pivots = calculate_pivots(
        candle["high"],
        candle["low"],
        candle["close"]
    )

    prefix = timeframe.capitalize()

    return {
        f"{prefix}_{k}": v
        for k, v in pivots.items()
    }


def get_all_pivots(symbol, trade_date):

    result = {}

    for timeframe in [

        "daily",

        "weekly",

        "monthly"

    ]:

        result.update(

            pivots_for(

                symbol,

                trade_date,

                timeframe

            )

        )

    return result