import pandas as pd


def percentage(series):
    """
    Percentage of True values in a boolean series.
    """

    if len(series) == 0:
        return 0

    return round(series.fillna(False).mean() * 100, 2)


def average(series):

    series = series.dropna()

    if len(series) == 0:
        return None

    return round(series.mean(), 2)


def build_statistics(report):

    stats = []

    # ----------------------------------------------------
    # Overall
    # ----------------------------------------------------

    stats.append({
        "Metric": "Total Trades",
        "Value": len(report)
    })

    stats.append({
        "Metric": "Unique Symbols",
        "Value": report["symbol"].nunique()
    })

    if "trade_date" in report.columns:

        stats.append({
            "Metric": "Trading Days",
            "Value": report["trade_date"].nunique()
        })

    # ----------------------------------------------------
    # Profit
    # ----------------------------------------------------

    if "profit" in report.columns:

        winners = report[report["profit"] > 0]
        losers = report[report["profit"] <= 0]

        stats.append({
            "Metric": "Winning Trades",
            "Value": len(winners)
        })

        stats.append({
            "Metric": "Losing Trades",
            "Value": len(losers)
        })

        stats.append({
            "Metric": "Win Rate %",
            "Value": round(
                len(winners) / len(report) * 100,
                2
            )
        })

        stats.append({
            "Metric": "Average Profit",
            "Value": round(report["profit"].mean(), 2)
        })

    # ----------------------------------------------------
    # Hit %
    # ----------------------------------------------------

    hit_columns = sorted([
        c for c in report.columns
        if c.startswith("Hit_")
    ])

    for col in hit_columns:

        stats.append({

            "Metric": col,

            "Value": percentage(report[col])

        })

    # ----------------------------------------------------
    # Minutes
    # ----------------------------------------------------

    minute_columns = sorted([
        c for c in report.columns
        if c.startswith("Minutes_")
    ])

    for col in minute_columns:

        stats.append({

            "Metric": f"Average {col}",

            "Value": average(report[col])

        })

    # ----------------------------------------------------
    # Trading Quality
    # ----------------------------------------------------

    quality_columns = [

        "MFE",

        "MAE",

        "ExitEfficiency",

        "HoldToClosePct",

        "HoldToHighPct",

        "HoldToLowPct"

    ]

    for col in quality_columns:

        if col in report.columns:

            stats.append({

                "Metric": f"Average {col}",

                "Value": average(report[col])

            })

    return pd.DataFrame(stats)