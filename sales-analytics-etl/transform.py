import pandas as pd


def transform(user,orders):
    user = user.rename(columns={"id": "customer_id"})
    user["company_name"] = user["company"].apply(
    lambda x: x["name"]
)   
    user = user[
    ["customer_id", "name", "company_name"]
]
    df = pd.merge(
    user,
    orders,
    on="customer_id",
    how="inner"
)
    df["order_category"] = df["amount"].apply(
    lambda x: "Large"
    if x > 1000
    else "Medium"
    if x >= 500
    else "Small"
)
    df = df[["customer_id", "name", "company_name","amount","order_category"]]

    return df