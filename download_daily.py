import os
import pandas as pd

from modules.auth import get_kite
from modules.instruments import load_instruments, get_token

kite = get_kite()

inst = load_instruments(kite)

tradebook = pd.read_csv("data/trades/tradebook-2026.csv")

symbols = sorted(tradebook["symbol"].unique())

print("Total Symbols:", len(symbols))

symbol = "SAIL"

token = get_token(inst, symbol)

print("Token:", token)

for interval, folder in [
    ("day", "daily"),
    ("week", "weekly"),
   
]:

    print("\nDownloading", interval)

    data = kite.historical_data(
        instrument_token=token,
        from_date="2023-01-01",
to_date="2026-12-31",
        interval=interval
    )

    print("Rows:", len(data))

    if len(data):

        os.makedirs(f"data/{folder}", exist_ok=True)

        df = pd.DataFrame(data)

        print(df.head())

        filename = f"data/{folder}/{symbol}.parquet"

        df.to_parquet(filename)

        print("Saved:", filename)