import psycopg2
import requests
import pandas as pd
from sqlalchemy import create_engine
from urllib.parse import quote_plus

password = quote_plus("Zoro@123")

engine = create_engine(
    f"postgresql+psycopg2://postgres:{password}@localhost:5432/sales_db"
)

conn = psycopg2.connect(
    host="localhost",
    database="sales_db",
    user="postgres",
    password="Zoro@123"
)

print("Connected!")
conn.close()

def extract():
    response = requests.get("https://jsonplaceholder.typicode.com/users")
    data = response.json()
    df_user = pd.DataFrame(data)
    df_orders = pd.read_csv("orders.csv")

    return df_user,df_orders

def transform(df_user,df_orders):
    df_user = df_user.rename(columns={"id":"customer_id"})
    df_user["company_name"] = df_user["company"].apply(
        lambda x: x["name"]
    )

    df_user = df_user[["customer_id","name","company_name"]]

    df = pd.merge(df_user,df_orders,on="customer_id",how="inner")
    df["order_category"] = df["amount"].apply(
        lambda x: "Large" if x > 1000 else "Medium" if x >= 500 else "Small"
    )

    df = df[["name","company_name","customer_id","amount","order_category"]]
    return df

def load(df):
    df.to_sql(
    "customer_orders",
    engine,
    if_exists="replace",
    index=False
)
    
def validate():
    q = "select * from customer_orders limit 5"
    i = pd.read_sql(q,engine)
    print(i)

def main():
    df_user,df_orders = extract()
    df = transform(df_user,df_orders)
    load(df)
    validate()

    print("Everything Works!!!")

if __name__ == "__main__":
    main()

    

    



