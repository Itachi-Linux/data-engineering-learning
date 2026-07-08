import pandas as pd

try:
    # STEP 1: INPUT
    df = pd.read_csv("trips.csv")

    # STEP 2: CLEAN / FIX DATA

    # Convert fare to numeric (invalid → NaN)
    df["fare"] = pd.to_numeric(df["fare"], errors="coerce")

    # Drop rows with missing fare or rating
    df = df.dropna(subset=["fare", "rating"])

    # Remove negative or zero fare
    df = df[df["fare"] > 0]

    # STEP 3: TRANSFORM
    df["fare_tax"] = (df["fare"] * 1.1).round(2)

    df["rating_category"] = df["rating"].apply(
        lambda x: "Good" if x >= 4.5 else "Average"
    )

    # STEP 4: OUTPUT
    df.to_csv("clean_output.csv", index=False)

    print("Pipeline executed successfully!")

except Exception as e:
    print("Error occurred:", e)