from extract import extract
from transform import transform

def main():
    users, orders = extract()

    df = transform(users, orders)

    print(df.head())

if __name__ == "__main__":
    main()