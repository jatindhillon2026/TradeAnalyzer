from kiteconnect import KiteConnect
from dotenv import load_dotenv
import json
import os

from modules.tradebook import load_tradebook
from modules.instruments import load_instruments, get_token
from modules.downloader import download_day

load_dotenv()

# Read API Key
api_key = os.getenv("KITE_API_KEY")

# Read today's access token
with open("token.json", "r") as f:
    access_token = json.load(f)["access_token"]

# Connect to Kite
kite = KiteConnect(api_key=api_key)
kite.set_access_token(access_token)

# Load tradebook
df = load_tradebook("data/trades/tradebook-2026.csv")

# Trade date only
df["trade_day"] = df["order_execution_time"].dt.date

# Unique symbol/day combinations
unique = (
    df[["symbol", "trade_day"]]
    .drop_duplicates()
    .sort_values(["trade_day", "symbol"])
)

print(f"Need to download {len(unique)} symbol-days")

# Load NSE instruments
inst = load_instruments(kite)

for i, (_, row) in enumerate(unique.iterrows()):

    symbol = row["symbol"]
    trade_day = str(row["trade_day"])

    print(f"\n{i+1}/{len(unique)}  {symbol}  {trade_day}")

    token = get_token(inst, symbol)

    if token is None:
        print("Instrument not found")
        continue

    try:
        download_day(
            kite,
            token,
            symbol,
            trade_day
        )
    except Exception as e:
        print(e)

print("\nFinished")