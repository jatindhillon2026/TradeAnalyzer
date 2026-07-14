import pandas as pd

from modules.analytics_engine import analyze_trade
from modules.feature_engine import build_features
from modules.entry_quality import entry_quality
from modules.pivot_engine import get_all_pivots
from modules.behavior_engine import analyze_levels
from modules.trade_score import build_trade_scores
from modules.report_engine import generate_reports


def process_trade(trade):

    row = trade.to_dict()

    # ---------------- Analytics ----------------

    row.update(analyze_trade(trade))

    # ---------------- Features -----------------

    row.update(build_features(trade))

    # -------------- Entry Quality --------------

    row.update(entry_quality(trade))

    # ----------------- Pivots ------------------

    pivots = get_all_pivots(
        trade["symbol"],
        trade["trade_date"]
    )

    row.update(pivots)

    levels = {
        k: v
        for k, v in pivots.items()
        if k.endswith(("Pivot", "R1", "R2", "R3"))
    }

    trade_day = str(
        pd.to_datetime(
            trade["trade_date"]
        ).date()
    )

    row.update(
        analyze_levels(
            trade["symbol"],
            trade_day,
            trade["entry_time"],
            levels
        )
    )

    return row


def main():

    print("=" * 70)
    print("TRADE ANALYZER v1.0")
    print("=" * 70)

    trades = pd.read_excel(
        "reports/completed_trades.xlsx"
    )

    print(f"Trades : {len(trades)}")
    print()

    results = []

    total = len(trades)

    for i, (_, trade) in enumerate(
        trades.iterrows(),
        start=1
    ):

        print(f"[{i:03}/{total}] {trade['symbol']}")

        results.append(
            process_trade(trade)
        )

    report = pd.DataFrame(results)

    # -----------------------------
    # Trade Score
    # -----------------------------

    report = build_trade_scores(report)

    # -----------------------------
    # Generate ALL Reports
    # -----------------------------

    generate_reports(report)

    print()
    print("=" * 70)
    print("ANALYSIS COMPLETE")
    print("=" * 70)

    print(f"Trades          : {len(report)}")
    print(f"Symbols         : {report['symbol'].nunique()}")
    print(f"Average Score   : {round(report['TradeScore'].mean(),2)}")

    print()

    print("Reports generated successfully.")


if __name__ == "__main__":
    main()