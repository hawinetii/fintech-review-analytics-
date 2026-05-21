import pandas as pd

reviews_df = pd.read_csv(
    "data/raw/bank_reviews.csv"
)

reviews_df.drop_duplicates(inplace=True)

reviews_df.dropna(
    subset=["review", "rating"],
    inplace=True
)

reviews_df["review"] = (
    reviews_df["review"]
    .str.strip()
)

reviews_df["date"] = pd.to_datetime(
    reviews_df["date"]
).dt.strftime("%Y-%m-%d")

reviews_df.to_csv(
    "data/processed/clean_reviews.csv",
    index=False
)

print("Preprocessing completed.")
