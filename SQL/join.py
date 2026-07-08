import sqlite3
import pandas as pd

conn = sqlite3.connect("trips.db")

df_trips = pd.read_csv("SQL/trips.csv")
df_drivers = pd.read_csv("SQL/driver.csv")

df_trips.to_sql("trips",conn,if_exists="replace",index=False)
df_drivers.to_sql("drivers",conn,if_exists="replace",index=False)

query1 = "select * from drivers"
drivers = pd.read_sql(query1,conn)

query2 = "select * from trips"
trips = pd.read_sql(query2,conn)

print(drivers)
print(trips)

query3 = "select d.driver_name,t.city,t.fare from trips t join drivers d on d.driver_id = t.driver_id"

join = pd.read_sql(query3,conn)

print(join)

query4 = "select d.driver_name,sum(t.fare) as total from trips t join drivers d on d.driver_id = t.driver_id group by d.driver_name"

total_fare = pd.read_sql(query4,conn)

print(total_fare)

query5 = "select d.driver_name, sum(t.fare) as total from trips t join drivers d on d.driver_id = t.driver_id group by d.driver_name order by total desc limit 1"

highest = pd.read_sql(query5,conn)

print(highest)

query6 = "select d.driver_name, count(*) from trips t join drivers d on d.driver_id = t.driver_id group by d.driver_name"