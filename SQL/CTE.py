import pandas as pd
import sqlite3

conn = sqlite3.connect("trips.db")

df_trips = pd.read_csv("SQL/trips.csv")
df_drivers = pd.read_csv("SQL/driver.csv")

df_trips.to_sql("trips",conn,if_exists="replace",index=False)
df_drivers.to_sql("drivers",conn,if_exists="replace",index=False)

p1 = """ with total as(
select city, sum(fare) as total_fare from trips
group by city
)
select * from total 
order by total_fare desc
limit 1
"""

print(pd.read_sql(p1,conn))

p2="""SELECT *
FROM (
    SELECT
        city,
        fare,
        ROW_NUMBER() OVER(
            PARTITION BY city
            ORDER BY fare DESC
        ) as rn
    FROM trips
)
WHERE rn = 1
"""

print(pd.read_sql(p2,conn))
query = """
SELECT *
FROM (
    SELECT
        t.city,
        d.driver_name,
        t.fare,
        ROW_NUMBER() OVER(
            PARTITION BY t.city
            ORDER BY t.fare DESC
        ) as rn
    FROM trips t
    JOIN drivers d
    ON t.driver_id = d.driver_id
)
WHERE rn = 1
"""

print(pd.read_sql(query, conn))

p4 = """select driver_name,fare, rank() over(partition by driver_name order by fare desc) from trips"""

print(pd.read_sql(p4,conn))