
import json

from pathlib import Path
from sklearn.metrics import precision_recall_fscore_support

from src.nlp.ner import extract_entities


# Project paths
PROJECT_ROOT = Path(__file__).resolve().parents[2]

DATASET_PATH = (
    PROJECT_ROOT
    / "data"
    / "processed"
    / "ner_evaluation.json"
)


def load_evaluation_data():

    """
    Load manually annotated evaluation dataset.
    """

    with open(DATASET_PATH, "r", encoding="utf-8") as file:
        data = json.load(file)

    return data


def flatten_entities(entities):

    """
    Convert nested entity dictionary into
    category-based sets for evaluation.
    """

    flattened = {
        "languages": set(entities["languages"]),
        "versions": set(
            (item["software"].lower(), item["version"])
            for item in entities["versions"]
        ),
        "errors": set(entities["errors"])
    }

    for category, values in entities["technologies"].items():
        flattened[category] = set(values)

    return flattened


def evaluate_ner():

    """
    Evaluate the rule-based NER system.
    """

    dataset = load_evaluation_data()

    categories = [
        "languages",
        "versions",
        "libraries",
        "tools",
        "frameworks",
        "databases",
        "errors"
    ]

    y_true = {category: [] for category in categories}
    y_pred = {category: [] for category in categories}

    for sample in dataset:

        text = sample["text"]

        actual_entities = flatten_entities(sample["entities"])
        predicted_entities = flatten_entities(
            extract_entities(text)
        )

        for category in categories:

            actual = actual_entities[category]
            predicted = predicted_entities[category]

            all_entities = actual.union(predicted)

            for entity in all_entities:

                y_true[category].append(
                    1 if entity in actual else 0
                )

                y_pred[category].append(
                    1 if entity in predicted else 0
                )

    print("\n========== DEV SAGE NER EVALUATION ==========")

    for category in categories:

        precision, recall, f1, _ = precision_recall_fscore_support(
            y_true[category],
            y_pred[category],
            average="binary",
            zero_division=0
        )

        print(f"\nCategory: {category.upper()}")
        print(f"Precision: {precision:.4f}")
        print(f"Recall:    {recall:.4f}")
        print(f"F1-score:  {f1:.4f}")

    print("\n==============================================")


if __name__ == "__main__":

    evaluate_ner()
