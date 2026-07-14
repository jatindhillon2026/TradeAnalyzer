from kiteconnect import KiteConnect
from dotenv import load_dotenv
import os

from modules.instruments import load_instruments,get_token
from modules.downloader import download_day

load_dotenv()

kite=KiteConnect(api_key=os.getenv("KITE_API_KEY"))
kite.set_access_token("cFz6ty8OrkocfuqG12XjsA8QAqYsaKb1")

inst=load_instruments(kite)

token=get_token(inst,"RELIANCE")

download_day(
    kite,
    token,
    "RELIANCE",
    "2025-07-01"
)