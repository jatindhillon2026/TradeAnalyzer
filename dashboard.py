import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(
    page_title="Trade Analyzer",
    page_icon="📈",
    layout="wide"
)

st.title("📈 Trade Analyzer Dashboard")

df = pd.read_excel("reports/trade_analysis.xlsx")

# ---------------- Sidebar ----------------

st.sidebar.header("Filters")

symbols = ["All"] + sorted(df["symbol"].dropna().unique())

selected_symbol = st.sidebar.selectbox(
    "Symbol",
    symbols
)

if selected_symbol != "All":
    df = df[df["symbol"] == selected_symbol]

if "TradeScore" in df.columns:

    score = st.sidebar.slider(
        "Minimum Trade Score",
        0,
        100,
        0
    )

    df = df[df["TradeScore"] >= score]

# ---------------- Metrics ----------------

c1, c2, c3, c4 = st.columns(4)

c1.metric("Trades", len(df))

c2.metric("Symbols", df["symbol"].nunique())

if "TradeScore" in df.columns:
    c3.metric(
        "Avg Score",
        round(df["TradeScore"].mean(), 2)
    )

if "profit" in df.columns:
    c4.metric(
        "Total Profit",
        round(df["profit"].sum(), 2)
    )

st.divider()

# ---------------- Charts ----------------

left, right = st.columns(2)

if "TradeScore" in df.columns:

    fig = px.histogram(
        df,
        x="TradeScore",
        nbins=20,
        title="Trade Score Distribution"
    )

    left.plotly_chart(
        fig,
        use_container_width=True
    )

if "MFE" in df.columns:

    fig = px.scatter(
        df,
        x="MFE",
        y="MAE",
        color="symbol",
        title="MFE vs MAE"
    )

    right.plotly_chart(
        fig,
        use_container_width=True
    )

st.divider()

st.subheader("Trades")

st.dataframe(
    df,
    use_container_width=True,
    height=650
)