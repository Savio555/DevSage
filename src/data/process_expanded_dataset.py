
import pandas as pd
from pathlib import Path

from src.data.preprocess import (
    preprocess_text,
    extract_code
)


PROJECT_ROOT = Path(__file__).resolve().parents[2]

INPUT_PATH = (
    PROJECT_ROOT
    / "data"
    / "raw"
    / "stackoverflow_expanded.csv"
)

OUTPUT_PATH = (
    PROJECT_ROOT
    / "data"
    / "processed"
    / "stackoverflow_expanded_processed.csv"
)


def process_dataset():

    print("\n========== EXPANDED DATASET PROCESSING ==========")

    # Load expanded raw dataset
    df = pd.read_csv(INPUT_PATH)

    print("Raw questions:", len(df))

    # Validate required columns
    required_columns = [
        "question_id",
        "title",
        "question_body",
        "accepted_answer",
        "question_url",
        "tags"
    ]

    missing_columns = [
        column
        for column in required_columns
        if column not in df.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Missing required columns: {missing_columns}"
        )

    # Remove duplicate question IDs
    df = df.drop_duplicates(
        subset=["question_id"]
    ).copy()

    # Clean question titles
    df["clean_title"] = (
        df["title"]
        .fillna("")
        .apply(preprocess_text)
    )

    # Clean question descriptions
    df["clean_question"] = (
        df["question_body"]
        .fillna("")
        .apply(preprocess_text)
    )

    # Clean accepted answers
    df["clean_answer"] = (
        df["accepted_answer"]
        .fillna("")
        .apply(preprocess_text)
    )

    # Extract code blocks
    df["question_code"] = (
        df["question_body"]
        .fillna("")
        .apply(extract_code)
    )

    df["answer_code"] = (
        df["accepted_answer"]
        .fillna("")
        .apply(extract_code)
    )

    # Combine text for NLP and retrieval
    df["combined_text"] = (
        df["clean_title"] + " "
        + df["clean_question"] + " "
        + df["clean_answer"]
    )

    # Save processed dataset
    OUTPUT_PATH.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    df.to_csv(
        OUTPUT_PATH,
        index=False
    )

    print("\nProcessing completed!")

    print("Processed dataset shape:", df.shape)

    print("Unique questions:", df["question_id"].nunique())

    print("Saved to:", OUTPUT_PATH)

    print("\nSample processed title:")
    print(df.iloc[0]["clean_title"])

    print("\nSample processed question:")
    print(df.iloc[0]["clean_question"][:300])

    print("\nQuestion code blocks:")
    print(len(df.iloc[0]["question_code"]))

    print("\n================================================")


if __name__ == "__main__":
    process_dataset()
