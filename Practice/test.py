import pandas as pd

df = pd.read_csv("Practice/trips2.csv")

df["fare"] = pd.to_numeric(df["fare"],errors="coerce")

df = df.dropna(subset=["fare","rating"])

df = df[df["fare"]>0]

df["fare_tax"] = (df["fare"]*1.1).round(1)

df["catagory"] = df["rating"].apply(
    lambda x: "Good" if x > 4.5 else "Poor"
)

df.to_csv("final.csv",index=False)

