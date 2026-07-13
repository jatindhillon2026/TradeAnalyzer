import os
import pandas as pd

def download_day(kite, token, symbol, trade_day):

    filename = f"data/candles/{symbol}_{trade_day}.parquet"

    if os.path.exists(filename):
        print(f"Skipping {filename}")
        return

    candles = kite.historical_data(
        instrument_token=token,
        from_date=f"{trade_day} 09:15:00",
        to_date=f"{trade_day} 15:30:00",
        interval="minute"
    )

    if not candles:
        print(f"No data for {symbol} {trade_day}")
        return

    df = pd.DataFrame(candles)

    os.makedirs("data/candles", exist_ok=True)
    df.to_parquet(filename)

    print(f"Saved {filename}")