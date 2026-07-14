import pandas as pd


def build_entry_time_statistics(report):

    df = report.copy()

    df["entry_time"] = pd.to_datetime(df["entry_time"])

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

    bins = [
        ("09:15", "09:30"),
        ("09:30", "10:00"),
        ("10:00", "10:30"),
        ("10:30", "11:00"),
        ("11:00", "12:00"),
        ("12:00", "15:30")
    ]

    rows = []

    for start, end in bins:

        s = pd.to_datetime(start).time()
        e = pd.to_datetime(end).time()

        x = df[
            (df["entry_time"].dt.time >= s) &
            (df["entry_time"].dt.time < e)
        ]

        if len(x) == 0:
            continue

        row = {}

        row["Entry Window"] = f"{start}-{end}"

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
            row["Avg MFE"] = round(x["MFE"].mean(), 2)

        if "MAE" in x.columns:
            row["Avg MAE"] = round(x["MAE"].mean(), 2)

        if "ExitEfficiency" in x.columns:
            row["Exit Efficiency"] = round(
                x["ExitEfficiency"].mean(),
                2
            )

        rows.append(row)

    return pd.DataFrame(rows)