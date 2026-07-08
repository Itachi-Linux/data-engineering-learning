import requests
import pandas as pd

def extract():
    response = requests.get("https://jsonplaceholder.typicode.com/users")
    data = response.json()

    users = pd.DataFrame(data)

    orders = pd.read_csv("orders.csv")

    return users, orders