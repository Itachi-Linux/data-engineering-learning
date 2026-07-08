import pandas as pd

df = pd.read_csv("trips.csv")

df["fare"] = pd.to_numeric(df["fare"],errors="coerce")

df.drop_duplicates()

df["fare_category"] = df["fare"].apply(
    lambda x: "High" if x >500 else "Low"
)

df.to_csv("SQL/cleaned.csv",index=False)

print(df)