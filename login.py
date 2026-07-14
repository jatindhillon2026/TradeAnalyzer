from kiteconnect import KiteConnect
from dotenv import load_dotenv
import os
import json

load_dotenv()

api_key = os.getenv("KITE_API_KEY")
api_secret = os.getenv("KITE_API_SECRET")

kite = KiteConnect(api_key=api_key)

print("\nOpen this URL in your browser:\n")
print(kite.login_url())

request_token = input("\nPaste request_token here: ").strip()

data = kite.generate_session(
    request_token,
    api_secret=api_secret
)

access_token = data["access_token"]

kite.set_access_token(access_token)

# Save token locally
with open("token.json", "w") as f:
    json.dump({"access_token": access_token}, f, indent=4)

print("\n✅ Login successful")
print("Access token saved to token.json")