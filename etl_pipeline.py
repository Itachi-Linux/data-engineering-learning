import pandas as pd


def extract():
    df = pd.read_csv("food_orders.csv")
    return df


def transform(df):
    df["items"] = pd.to_numeric(df["items"], errors="coerce")
    df["total_bill"] = pd.to_numeric(df["total_bill"], errors="coerce")

    df = df.drop_duplicates()
    df = df.dropna(subset=["items"])

    return df


def add_bill_category(df):
    df["bill_category"] = df["total_bill"].apply(
        lambda x: "Large" if x > 1000
        else "Medium" if x >= 500
        else "Small"
    )

    return df


def city_report(df):
    city_total = df.groupby("city")["total_bill"].sum()
    return city_total


def restaurant_report(df):
    restaurant_total = df.groupby("restaurant")["total_bill"].sum()
    return restaurant_total


def top_customer(df):
    customer = (
        df.groupby("customer")["total_bill"]
        .sum()
        .idxmax()
    )

    return customer


def best_restaurant(df):
    restaurant = (
        df.groupby("restaurant")["rating"]
        .mean()
        .idxmax()
    )

    return restaurant


def summary_stats(df):
    total_orders = len(df)

    total_revenue = df["total_bill"].sum()

    highest_bill = df["total_bill"].max()

    average_bill = df["total_bill"].mean()

    average_rating = df["rating"].mean()

    print("\n===== Summary Statistics =====")
    print("Total Orders:", total_orders)
    print("Total Revenue:", total_revenue)
    print("Highest Bill:", highest_bill)
    print("Average Bill:", round(average_bill, 2))
    print("Average Rating:", round(average_rating, 2))


def load(df):
    df.to_csv("clean_food_orders.csv", index=False)
    print("\nFile saved successfully.")


def main():
    df = extract()

    df = transform(df)

    df = add_bill_category(df)

    print("\n===== City Report =====")
    print(city_report(df))

    print("\n===== Restaurant Report =====")
    print(restaurant_report(df))

    print("\n===== Top Customer =====")
    print(top_customer(df))

    print("\n===== Best Restaurant =====")
    print(best_restaurant(df))

    summary_stats(df)

    load(df)

    print("\nETL Pipeline Completed Successfully")


if __name__ == "__main__":
    main()