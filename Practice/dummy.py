import pandas as pd

df = pd.read_csv("Practice/trips2.csv")

df["fare"] = pd.to_numeric(df["fare"],errors="coerce")

# print(df[df["fare"] == df["fare"].min()])

# print(df[(df["fare"]>=200)&(df["fare"]<=500)])

print(df.duplicated().sum())

print(df["city"].value_counts().head(2))

print(df.groupby("city")["fare"].agg(["mean","median","min","max"]))

print(df.groupby("city").agg(
    total = ("fare","sum"),
    avg = ("fare","mean")
))




