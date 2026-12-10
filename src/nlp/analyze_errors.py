
import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline


def main():

    df = pd.read_csv(
        "data/processed/stackoverflow_labeled.csv"
    )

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

    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.2,
        random_state=42,
        stratify=y
    )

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

    model.fit(X_train, y_train)

    predictions = model.predict(X_test)

    results = pd.DataFrame({
    "question": X_test.values,
    "tags": df.loc[X_test.index, "tags"].values,
    "actual_category": y_test.values,
    "predicted_category": predictions
    })

    errors = results[
        results["actual_category"]
        != results["predicted_category"]
    ]

    print("\nTotal incorrect predictions:", len(errors))

    print("\nMisclassified questions:\n")

    for _, row in errors.iterrows():

        print("Question:", row["question"][:200])
        print("Tags:", row["tags"])
        print("Actual:", row["actual_category"])
        print("Predicted:", row["predicted_category"])
        print("-" * 70)


if __name__ == "__main__":
    main()
