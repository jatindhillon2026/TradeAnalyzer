from modules.statistics_engine import build_statistics
from modules.symbol_statistics import build_symbol_statistics
from modules.weekday_statistics import build_weekday_statistics
from modules.entry_time_statistics import build_entry_time_statistics
from modules.pattern_finder import build_pattern_report
from modules.insight_engine import generate_insights


def generate_reports(report):

    # -----------------------------------
    # Main Report
    # -----------------------------------

    report.to_excel(
        "reports/trade_analysis.xlsx",
        index=False
    )

    # -----------------------------------
    # Statistics
    # -----------------------------------

    build_statistics(report).to_excel(
        "reports/statistics.xlsx",
        index=False
    )

    build_symbol_statistics(report).to_excel(
        "reports/symbol_statistics.xlsx",
        index=False
    )

    build_weekday_statistics(report).to_excel(
        "reports/weekday_statistics.xlsx",
        index=False
    )

    build_entry_time_statistics(report).to_excel(
        "reports/entry_time_statistics.xlsx",
        index=False
    )

    build_pattern_report(report).to_excel(
        "reports/pattern_report.xlsx",
        index=False
    )

    generate_insights(report).to_excel(
        "reports/insights.xlsx",
        index=False
    )

    # -----------------------------------
    # Top Trades
    # -----------------------------------

    report.sort_values(
        "TradeScore",
        ascending=False
    ).head(25).to_excel(
        "reports/top_trades.xlsx",
        index=False
    )

    report.sort_values(
        "TradeScore"
    ).head(25).to_excel(
        "reports/bottom_trades.xlsx",
        index=False
    )