import requests
import pandas as pd

url = "https://jsonplaceholder.typicode.com/users"

response = requests.get(url)

print(response.status_code)

data = response.json()

df = pd.DataFrame(data)

print(df.head())
print(df.columns)

print(df["company"][0]["name"])

df["company_name"] = df["company"].apply(
    lambda x: x["name"]
)

df["city"] = df["address"].apply(
    lambda x: x["city"]
)

df1 = df[["name","email","company_name","city"]]

print(df1)

users = df1.groupby("city")["name"].count().sort_values(ascending=False)

print(users)