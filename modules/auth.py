import json
import os
from dotenv import load_dotenv
from kiteconnect import KiteConnect

load_dotenv()


def get_kite():
    api_key = os.getenv("KITE_API_KEY")

    with open("token.json", "r") as f:
        access_token = json.load(f)["access_token"]

    kite = KiteConnect(api_key=api_key)
    kite.set_access_token(access_token)

    return kite