from transformers import pipeline
import pandas as pd

classifier = pipeline(
    "sentiment-analysis"
)

reviews_df = pd.read_csv(
    "data/processed/clean_reviews.csv"
)

labels = []
scores = []

for review in reviews_df["review"]:

    result = classifier(review[:512])[0]

    labels.append(result["label"])
    scores.append(result["score"])

reviews_df["sentiment_label"] = labels
reviews_df["sentiment_score"] = scores

reviews_df.to_csv(
    "data/processed/sentiment_reviews.csv",
    index=False
)

print("Sentiment analysis completed.")
