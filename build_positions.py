import pandas as pd
from modules.tradebook import load_tradebook

df = load_tradebook("data/trades/tradebook-2026.csv")

df = df.sort_values("order_execution_time")

positions = []

for symbol in df["symbol"].unique():

    s = df[df["symbol"] == symbol].copy()

    current_qty = 0
    buys = []
    sells = []

    for _, row in s.iterrows():

        qty = float(row["quantity"])

        if row["trade_type"] == "buy":
            current_qty += qty
            buys.append(row)

        else:
            current_qty -= qty
            sells.append(row)

        if current_qty == 0 and buys and sells:

            buy_df = pd.DataFrame(buys)
            sell_df = pd.DataFrame(sells)

            entry_price = (
                (buy_df["price"] * buy_df["quantity"]).sum()
                / buy_df["quantity"].sum()
            )

            exit_price = (
                (sell_df["price"] * sell_df["quantity"]).sum()
                / sell_df["quantity"].sum()
            )

            positions.append({
                "symbol": symbol,
                "trade_date": buy_df.iloc[0]["trade_date"],
                "entry_time": buy_df["order_execution_time"].min(),
                "exit_time": sell_df["order_execution_time"].max(),
                "entry_price": round(entry_price,2),
                "exit_price": round(exit_price,2),
                "qty": buy_df["quantity"].sum()
            })

            buys = []
            sells = []

df_pos = pd.DataFrame(positions)

print(df_pos.head())

print()
print("Completed Trades :", len(df_pos))

df_pos.to_excel(
    "reports/completed_trades.xlsx",
    index=False
)

print("Saved reports/completed_trades.xlsx")