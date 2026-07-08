import pandas as pd

df = pd.read_csv("Practice\practice2.csv")

df["fare"] = pd.to_numeric(df["fare"],errors='coerce')
df["rating"] = pd.to_numeric(df["rating"],errors='coerce')

df = df.dropna(subset=["fare","rating"])

df = df[df["fare"]>0]

print(df)

fare_driver = df.groupby("driver_name")["fare"].sum()

print(fare_driver)

Max_fare = (fare_driver).idxmax()

print(Max_fare)

df = pd.to_datetime