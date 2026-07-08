import requests
import pandas as pd
import sqlite3

def extract():
    response = requests.get("https://jsonplaceholder.typicode.com/users")
    data = response.json()
    df1 = pd.DataFrame(data)

    df2 = pd.read_csv("orders.csv")

    return df1,df2

def transform(df1,df2):
    df1 = df1.rename(columns={"id":"customer_id"})

    df1["company_name"] = df1["company"].apply(
    lambda x: x["name"]
)

    df1 = df1[[
    "customer_id",
    "name",
    "email",
    "company_name"]]

    df = pd.merge(df1,df2,on="customer_id",how="inner")

    df["order_category"] = df["amount"].apply(
        lambda x: "Large" if x > 1000 else "Medium" if x >= 700 else "Small"
    )

    

    return df

def load(df):
    conn = sqlite3.connect("sales.db")
    df.to_sql("customer_orders",conn,if_exists ="replace",index=False)



def validate():
    conn = sqlite3.connect("sales.db")

    query = "select * from customer_orders limit 5"

    i = pd.read_sql(query, conn)

    print(i)

    conn.close()

def main():
    df1,df2 = extract()
    df = transform(df1,df2)
    load(df)
    validate()
    
    print("Pipline completed!!!")

if __name__ == "__main__":
    main()

