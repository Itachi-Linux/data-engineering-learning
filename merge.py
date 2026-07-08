import pandas as pd

customers = pd.DataFrame({
    "customer_id":[1,2,3,4],
    "name":["Arun","Ravi","Priya","John"]
})

payments = pd.DataFrame({
    "customer_id":[1,2,2,5],
    "amount":[500,700,900,1000]
})

inner = pd.merge(customers,payments,on="customer_id")
left = pd.merge(customers,payments,on="customer_id",how="left")
outer = pd.merge(customers,payments,on="customer_id",how="outer")

print(f"{inner}\n{left}\n{outer}")

