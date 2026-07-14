import pandas as pd


def calculate_trade_score(row):

    score = 0

    # ----------------------------
    # MFE
    # ----------------------------

    mfe = row.get("MFE", 0)

    if pd.notna(mfe):

        if mfe >= 5:
            score += 20
        elif mfe >= 3:
            score += 15
        elif mfe >= 2:
            score += 10
        elif mfe >= 1:
            score += 5

    # ----------------------------
    # Exit Efficiency
    # ----------------------------

    eff = row.get("ExitEfficiency", 0)

    if pd.notna(eff):

        if eff >= 80:
            score += 20
        elif eff >= 60:
            score += 15
        elif eff >= 40:
            score += 10
        elif eff >= 20:
            score += 5

    # ----------------------------
    # Pivot Hits
    # ----------------------------

    for col in row.index:

        if col.startswith("Hit_"):

            if bool(row[col]):
                score += 2

    # ----------------------------
    # Drawdown
    # ----------------------------

    mae = row.get("MAE", 0)

    if pd.notna(mae):

        if mae > -1:
            score += 20
        elif mae > -2:
            score += 15
        elif mae > -3:
            score += 10
        elif mae > -5:
            score += 5

    return min(score, 100)


def build_trade_scores(report):

    report = report.copy()

    report["TradeScore"] = report.apply(
        calculate_trade_score,
        axis=1
    )

    return report