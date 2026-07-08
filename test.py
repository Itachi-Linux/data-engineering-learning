import pandas as pd

df = pd.read_csv("trips.csv")

df["fare_Tax"] = (df["fare"]*1.1).round(2)


df["ratings"] = df["rating"].apply(
    lambda x: "Good" if x >=4.5 else "Poor"
)
df = df[df["fare"] > 120]

df.to_csv("test.csv",index=False)


print("Pipeline executed successfully!")
