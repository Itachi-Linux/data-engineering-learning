import requests
import pandas as pd


def extract():
    response = requests.get("https://jsonplaceholder.typicode.com/users")

    data = response.json()

    df = pd.DataFrame(data)

    return df


def transform(df):
    df["company_name"] = df["company"].apply(
        lambda x: x["name"]
    )

    df["city"] = df["address"].apply(
        lambda x: x["city"]
    )

    df = df[["id", "name", "email", "city", "company_name"]]

    return df


def summary_stats(df):
    total_users = df["name"].count()
    print(f"Total Users: {total_users}")

    total_cities = df["city"].nunique()
    print(f"Total Cities: {total_cities}")

    total_companies = df["company_name"].nunique()
    print(f"Total Companies: {total_companies}")

    print("\nUsers Per City:")
    print(df.groupby("city").size())


def load(df):
    df.to_csv("users_clean.csv", index=False)

    print("\nFile saved successfully.")


def main():
    df = extract()

    df = transform(df)

    summary_stats(df)

    load(df)

    print("\nETL Pipeline Completed Successfully")


if __name__ == "__main__":
    main()