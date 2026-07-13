import pandas as pd


def build_positions(df):
    """
    Merge exchange executions into logical trades.
    """

    df = df.copy()

    df = df.sort_values("order_execution_time")

    positions = []

    for symbol in df["symbol"].unique():

        sdf = df[df["symbol"] == symbol].copy()

        buys = sdf[sdf["trade_type"] == "BUY"]
        sells = sdf[sdf["trade_type"] == "SELL"]

        buy_qty = buys["quantity"].sum()
        sell_qty = sells["quantity"].sum()

        if buy_qty == 0 or sell_qty == 0:
            continue

        position = {
            "symbol": symbol,

            "entry_time":
                buys["order_execution_time"].min(),

            "exit_time":
                sells["order_execution_time"].max(),

            "entry_price":
                (
                    (buys["price"] * buys["quantity"]).sum()
                    /
                    buy_qty
                ),

            "exit_price":
                (
                    (sells["price"] * sells["quantity"]).sum()
                    /
                    sell_qty
                ),

            "quantity":
                min(buy_qty, sell_qty)
        }

        positions.append(position)

    return pd.DataFrame(positions)