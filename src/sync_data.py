from kiteconnect import KiteConnect
from dotenv import load_dotenv
import os

from modules.tradebook import load_tradebook
from modules.instruments import load_instruments, get_token
from modules.downloader import download_day

load_dotenv()

kite = KiteConnect(api_key=os.getenv("KITE_API_KEY"))

kite.set_access_token("cFz6ty8OrkocfuqG12XjsA8QAqYsaKb1python sync_data.py")

# Read tradebook
df = load_tradebook("data/trades/tradebook-2026.csv")

# Create trade date
df["trade_day"] = df["order_execution_time"].dt.date

# Unique symbol/day combinations
unique = (
    df[["symbol", "trade_day"]]
    .drop_duplicates()
    .sort_values(["trade_day", "symbol"])
)

print(f"Need to download {len(unique)} days")

# Instrument list
inst = load_instruments(kite)

for i, (_, row) in enumerate(unique.iterrows()):

    print(f"Processing {i+1}/{len(unique)}")

    symbol = row["symbol"]
    trade_day = str(row["trade_day"])

    print(symbol, trade_day)

    token = get_token(inst, symbol)

    if token is None:
        print(f"Token not found for {symbol}")
        continue

    try:
        download_day(
            kite,
            token,
            symbol,
            trade_day
        )
    except Exception as e:
        print("ERROR:", e)

    symbol = row["symbol"]
    trade_day = str(row["trade_day"])

    token = get_token(inst, symbol)

    if token is None:
        print(f"Skipping {symbol}")
        continue

    try:
        download_day(
            kite,
            token,
            symbol,
            trade_day
        )
    except Exception as e:
        print(symbol, trade_day, e)