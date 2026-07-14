import os
import json
import pandas as pd
from kiteconnect import KiteConnect
from dotenv import load_dotenv

load_dotenv()


def get_kite():
    api_key = os.getenv("KITE_API_KEY")

    with open("token.json", "r") as f:
        token = json.load(f)["access_token"]

    kite = KiteConnect(api_key=api_key)
    kite.set_access_token(token)

    return kite


def save_history(kite, instrument_token, symbol, interval,
                 from_date="2024-01-01",
                 to_date="2026-12-31"):

    data = kite.historical_data(
        instrument_token=instrument_token,
        from_date=from_date,
        to_date=to_date,
        interval=interval
    )

    if not data:
        return

    df = pd.DataFrame(data)

    folder = f"data/{interval}"
    os.makedirs(folder, exist_ok=True)

    df.to_parquet(f"{folder}/{symbol}.parquet")