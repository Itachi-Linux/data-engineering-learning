import pandas as pd
from sqlalchemy import create_engine
from urllib.parse import quote_plus

password = quote_plus("Zoro@123")

engine = create_engine(f"postgresql+psycopg2://postgres:{password}@localhost:5432/sales_db")

q0 = "select * from customer_orders"

all = pd.read_sql(q0,engine)

print(all)

q1 = """with total as(
select name, sum(amount) as revenue, rank() over(order by sum(amount) desc) as rnk from customer_orders
group by name
order by revenue desc)

select * from total
where rnk = 2

"""

rn2 = pd.read_sql(q1,engine)
print(rn2)

q2 = """ 
select name, sum(amount) as revenue from customer_orders
group by name
having sum(amount) > (select avg(amount) from customer_orders)

"""

avg = pd.read_sql(q2,engine)
print(avg)

q3 = """ with total as(
select company_name, name, sum(amount) as revenue, rank() over(partition by company_name order by sum(amount) desc) as rnk from customer_orders
group by company_name, name
order by sum(amount) desc
)

select * from total
where rnk = 1
"""

t1 = pd.read_sql(q3,engine)
print(t1)