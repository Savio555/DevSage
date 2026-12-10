
import pandas as pd
import joblib

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline


def main():

    df = pd.read_csv(
        "data/processed/stackoverflow_labeled.csv"
    )

    # Select categories with at least 10 examples
    category_counts = df["category"].value_counts()

    valid_categories = category_counts[
        category_counts >= 10
    ].index

    df = df[
        df["category"].isin(valid_categories)
    ].copy()

    X = (
        df["clean_title"].fillna("")
        + " "
        + df["clean_question"].fillna("")
    )

    y = df["category"]

    model = Pipeline([
        (
            "tfidf",
            TfidfVectorizer(
                stop_words="english",
                ngram_range=(1, 2),
                max_features=5000,
                min_df=2
            )
        ),
        (
            "classifier",
            LogisticRegression(
                max_iter=1000,
                class_weight="balanced"
            )
        )
    ])

    # Train on all eligible records
    model.fit(X, y)

    # Save model
    output_path = "data/processed/devsage_classifier.joblib"

    joblib.dump(model, output_path)

    print("Model training completed!")
    print("Training records:", len(df))
    print("Categories:", len(model.classes_))
    print("Saved model to:", output_path)


if __name__ == "__main__":
    main()
