import sqlite3
import  pandas as pd

conn = sqlite3.connect("trips.db")

df = pd.read_csv("Practice/trips2.csv")

df.to_sql("trips",conn, if_exists="replace", index=False)

query = "SELECT * FROM trips"

result = pd.read_sql(query, conn)

print(result.head())