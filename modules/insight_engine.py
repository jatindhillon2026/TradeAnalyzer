import pandas as pd


def generate_insights(report):

    insights = []

    # -------------------------
    # Win Rate
    # -------------------------

    if "profit" in report.columns:

        winners = report[report["profit"] > 0]

        win_rate = round(
            len(winners) / len(report) * 100,
            2
        )

        insights.append({
            "Insight": "Overall Win Rate",
            "Value": f"{win_rate}%"
        })

    # -------------------------
    # Best Symbol
    # -------------------------

    if "profit" in report.columns:

        symbol = (
            report.groupby("symbol")["profit"]
            .sum()
            .sort_values(ascending=False)
        )

        if len(symbol):

            insights.append({

                "Insight": "Best Symbol",

                "Value": symbol.index[0]

            })

            insights.append({

                "Insight": "Profit From Best Symbol",

                "Value": round(symbol.iloc[0], 2)

            })

    # -------------------------
    # Best Weekday
    # -------------------------

    if "trade_date" in report.columns:

        x = report.copy()

        x["trade_date"] = pd.to_datetime(x["trade_date"])

        x["weekday"] = x["trade_date"].dt.day_name()

        if "profit" in x.columns:

            best = (

                x.groupby("weekday")["profit"]

                .mean()

                .sort_values(ascending=False)

            )

            insights.append({

                "Insight": "Best Weekday",

                "Value": best.index[0]

            })

    # -------------------------
    # Best Entry Hour
    # -------------------------

    if "entry_time" in report.columns:

        x = report.copy()

        x["entry_time"] = pd.to_datetime(x["entry_time"])

        x["Hour"] = x["entry_time"].dt.hour

        if "profit" in x.columns:

            best = (

                x.groupby("Hour")["profit"]

                .mean()

                .sort_values(ascending=False)

            )

            insights.append({

                "Insight": "Best Entry Hour",

                "Value": int(best.index[0])

            })

    # -------------------------
    # Average Trade Score
    # -------------------------

    if "TradeScore" in report.columns:

        insights.append({

            "Insight": "Average Trade Score",

            "Value": round(

                report["TradeScore"].mean(),

                2

            )

        })

    return pd.DataFrame(insights)