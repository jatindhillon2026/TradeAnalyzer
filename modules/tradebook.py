import pandas as pd


def load_tradebook(path):
    df = pd.read_csv(path)

    # Convert execution time
    df["order_execution_time"] = pd.to_datetime(df["order_execution_time"])

    # Sort by execution time
    df = df.sort_values("order_execution_time")

    return df