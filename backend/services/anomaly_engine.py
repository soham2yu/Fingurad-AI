import pandas as pd

def process_transactions(df, simulation_mode=True, available_features=None):
    df = df.copy()

    df["final_is_anomalous"] = False
    df["final_risk_score"] = 0
    df["final_reasons"] = [[]]
    df["hour"] = 0

    df.attrs["active_risks"] = []
    df.attrs["threshold"] = 0

    return df
