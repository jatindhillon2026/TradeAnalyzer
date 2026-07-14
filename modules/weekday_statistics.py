import pandas as pd


def build_weekday_statistics(report):

    df = report.copy()

    df["trade_date"] = pd.to_datetime(df["trade_date"])

    df["Weekday"] = df["trade_date"].dt.day_name()

    # Build profit if missing
    if "profit" not in df.columns:

        qty_col = None

        for c in df.columns:

            if c.lower() in ["qty", "quantity"]:

                qty_col = c
                break

        if qty_col is not None:

            df["profit"] = (
                df["exit_price"]
                - df["entry_price"]
            ) * df[qty_col]

    rows = []

    order = [
        "Monday",
        "Tuesday",
        "Wednesday",
        "Thursday",
        "Friday"
    ]

    for day in order:

        x = df[df["Weekday"] == day]

        if len(x) == 0:
            continue

        row = {}

        row["Weekday"] = day

        row["Trades"] = len(x)

        if "profit" in x.columns:

            winners = x[x["profit"] > 0]

            row["Win %"] = round(
                len(winners) / len(x) * 100,
                2
            )

            row["Average Profit"] = round(
                x["profit"].mean(),
                2
            )

            row["Total Profit"] = round(
                x["profit"].sum(),
                2
            )

        if "MFE" in x.columns:

            row["Avg MFE"] = round(
                x["MFE"].mean(),
                2
            )

        if "MAE" in x.columns:

            row["Avg MAE"] = round(
                x["MAE"].mean(),
                2
            )

        if "ExitEfficiency" in x.columns:

            row["Exit Efficiency"] = round(
                x["ExitEfficiency"].mean(),
                2
            )

        rows.append(row)

    return pd.DataFrame(rows)