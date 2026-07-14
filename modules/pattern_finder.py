import pandas as pd


def build_pattern_report(report):

    rows = []

    score_groups = [

        ("90-100", 90, 101),

        ("80-89", 80, 90),

        ("70-79", 70, 80),

        ("60-69", 60, 70),

        ("Below 60", 0, 60)

    ]

    for name, low, high in score_groups:

        df = report[
            (report["TradeScore"] >= low) &
            (report["TradeScore"] < high)
        ]

        if len(df) == 0:
            continue

        row = {}

        row["Score Range"] = name

        row["Trades"] = len(df)

        if "profit" in df.columns:

            winners = df[df["profit"] > 0]

            row["Win %"] = round(
                len(winners) / len(df) * 100,
                2
            )

            row["Average Profit"] = round(
                df["profit"].mean(),
                2
            )

        for metric in [

            "MFE",
            "MAE",
            "ExitEfficiency"

        ]:

            if metric in df.columns:

                row[f"Avg {metric}"] = round(
                    df[metric].mean(),
                    2
                )

        rows.append(row)

    return pd.DataFrame(rows)