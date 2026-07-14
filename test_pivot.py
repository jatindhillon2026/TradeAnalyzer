import pandas as pd

from modules.pivot_engine import get_all_pivots

trade = pd.read_excel(
    "reports/completed_trades.xlsx"
).iloc[0]

print(trade["symbol"])
print(trade["trade_date"])

print()

p = get_all_pivots(
    trade["symbol"],
    trade["trade_date"]
)

for k, v in p.items():
    print(k, ":", v)