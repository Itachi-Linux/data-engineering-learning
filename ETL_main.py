import pandas as pd

def extract():
    df = pd.read_csv("trips.csv")
    print(f"Load {len(df)} rows")
    return df

extract()