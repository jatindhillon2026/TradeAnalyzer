import pandas as pd


def average(series):

    series = series.dropna()

    if len(series) == 0:
        return None

    return round(series.mean(), 2)


def percentage(series):

    if len(series) == 0:
        return 0

    return round(series.fillna(False).mean() * 100, 2)


def build_symbol_statistics(report):

    report = report.copy()

    # -------------------------------------------------
    # Build Profit if missing
    # -------------------------------------------------

    qty_col = None

    for col in report.columns:

        if col.lower() in ["qty", "quantity"]:

            qty_col = col
            break

    if (
        "profit" not in report.columns
        and qty_col is not None
    ):

        report["profit"] = (
            report["exit_price"]
            - report["entry_price"]
        ) * report[qty_col]

    rows = []

    # -------------------------------------------------
    # Symbol Wise Statistics
    # -------------------------------------------------

    for symbol, df in report.groupby("symbol"):

        row = {}

        row["Symbol"] = symbol

        row["Trades"] = len(df)

        if "profit" in df.columns:

            winners = df[df["profit"] > 0]

            row["Winning Trades"] = len(winners)

            row["Losing Trades"] = len(df) - len(winners)

            row["Win %"] = round(
                len(winners) / len(df) * 100,
                2
            )

            row["Average Profit"] = round(
                df["profit"].mean(),
                2
            )

            row["Total Profit"] = round(
                df["profit"].sum(),
                2
            )

        # -----------------------------
        # Quality Metrics
        # -----------------------------

        metrics = [

            "MFE",

            "MAE",

            "ExitEfficiency",

            "HoldToClosePct",

            "HoldToHighPct",

            "HoldToLowPct"

        ]

        for metric in metrics:

            if metric in df.columns:

                row[f"Avg {metric}"] = average(df[metric])

        # -----------------------------
        # Pivot Hit %
        # -----------------------------

        hit_columns = sorted([
            c for c in df.columns
            if c.startswith("Hit_")
        ])

        for col in hit_columns:

            row[col] = percentage(df[col])

        rows.append(row)

    symbol_stats = pd.DataFrame(rows)

    if "Win %" in symbol_stats.columns:

        symbol_stats = symbol_stats.sort_values(
            by=[
                "Win %",
                "Total Profit"
            ],
            ascending=False
        )

    return symbol_stats.reset_index(drop=True)