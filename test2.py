import pandas as pd

df = pd.read_csv("trips.csv")

df["fare"] = pd.to_numeric(df["fare"],errors="coerce")

df = df.dropna(subset=["fare","rating"])

df = df[df["fare"]>0]

print(df)