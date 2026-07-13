from modules.tradebook import load_tradebook

df = load_tradebook("data/trades/tradebook-2026.csv")

print(df.columns.tolist())