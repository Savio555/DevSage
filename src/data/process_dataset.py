
import pandas as pd

from src.data.preprocess import (
    preprocess_text,
    extract_code
)


def process_dataset():

    # Load raw dataset
    df = pd.read_csv("data/raw/stackoverflow_python.csv")

    print("Processing", len(df), "questions...")

    # Clean question titles
    df["clean_title"] = df["title"].apply(preprocess_text)

    # Clean question descriptions
    df["clean_question"] = df["question_body"].apply(preprocess_text)

    # Clean accepted answers
    df["clean_answer"] = df["accepted_answer"].apply(preprocess_text)

    # Extract code from questions
    df["question_code"] = df["question_body"].apply(extract_code)

    # Extract code from answers
    df["answer_code"] = df["accepted_answer"].apply(extract_code)

    # Combine text for later NLP tasks
    df["combined_text"] = (
        df["clean_title"].fillna("") + " " +
        df["clean_question"].fillna("") + " " +
        df["clean_answer"].fillna("")
    )

    # Save processed dataset
    output_path = "data/processed/stackoverflow_processed.csv"

    df.to_csv(output_path, index=False)

    print("\nProcessing completed!")
    print("Dataset shape:", df.shape)
    print("Saved to:", output_path)

    print("\nSample processed title:")
    print(df.loc[0, "clean_title"])

    print("\nNumber of question code blocks in first row:")
    print(len(df.loc[0, "question_code"]))


if __name__ == "__main__":
    process_dataset()
