from modules.tradebook import load_tradebook

df = load_tradebook("data/trades/tradebook-2026.csv")

print(df.head())

print("\nTrade Types:")
print(df["trade_type"].unique())

print("\nSample:")
print(df[["symbol","trade_type","quantity","price"]].head(20))