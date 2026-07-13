from kiteconnect import KiteConnect
from dotenv import load_dotenv
import os

load_dotenv()

api_key = os.getenv("KITE_API_KEY")
api_secret = os.getenv("KITE_API_SECRET")

kite = KiteConnect(api_key=api_key)

print("Open this URL in your browser:\n")
print(kite.login_url())

request_token = input("\nPaste request_token here: ")

data = kite.generate_session(
    request_token,
    api_secret=api_secret
)

print("\nAccess Token:\n")
print(data["access_token"])