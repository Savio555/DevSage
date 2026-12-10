
import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline

from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix
)


def main():

    df = pd.read_csv(
        "data/processed/stackoverflow_labeled.csv"
    )

    # Keep categories with at least 10 examples
    category_counts = df["category"].value_counts()

    valid_categories = category_counts[
       category_counts >= 10
    ].index

    df = df[
       df["category"].isin(valid_categories)
    ].copy()

    print("Training records:", len(df))

    # Use only question information
    X = (
        df["clean_title"].fillna("")
        + " "
        + df["clean_question"].fillna("")
    )

    y = df["category"]

    # Split before fitting TF-IDF
    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.2,
        random_state=42,
        stratify=y
    )

    # Combine preprocessing and classification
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

    # Train
    model.fit(X_train, y_train)

    # Predict
    predictions = model.predict(X_test)

    # Evaluate
    print("\nAccuracy:", accuracy_score(y_test, predictions))

    print("\nClassification Report:")
    print(
        classification_report(
            y_test,
            predictions,
            zero_division=0
        )
    )

    print("\nConfusion Matrix:")
    print(
        confusion_matrix(
            y_test,
            predictions,
            labels=model.classes_
        )
    )

    print("\nModel training completed!")


if __name__ == "__main__":
    main()
