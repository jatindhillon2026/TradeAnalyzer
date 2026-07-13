import pandas as pd

def load_instruments(kite):
    instruments = kite.instruments("NSE")
    df = pd.DataFrame(instruments)
    return df

def get_token(df, symbol):
    row = df[df["tradingsymbol"] == symbol]

    if row.empty:
        return None

    return int(row.iloc[0]["instrument_token"])