
from pathlib import Path

import joblib

from src.nlp.ner import extract_entities
from src.search.similarity_search import SimilaritySearch


# Resolve project paths independently of the terminal directory
PROJECT_ROOT = Path(__file__).resolve().parents[1]

MODEL_PATH = (
    PROJECT_ROOT
    / "data"
    / "processed"
    / "devsage_classifier.joblib"
)


class DevSagePipeline:

    def __init__(self, top_k=5):

        # Validate saved model
        if not MODEL_PATH.exists():
            raise FileNotFoundError(
                f"Classification model not found: {MODEL_PATH}"
            )

        # Load existing trained classification model
        self.classifier = joblib.load(MODEL_PATH)

        # Initialize existing NER and similarity components
        self.top_k = top_k
        self.search_engine = SimilaritySearch()

        print("DevSage pipeline initialized successfully.")

    def analyze(self, question):

        """
        Analyze a programming-related technical issue.

        Returns:
            dict: Classification, extracted entities,
                  similar questions and accepted answers.
        """

        if not isinstance(question, str) or not question.strip():
            raise ValueError(
                "Please provide a valid technical question."
            )

        question = question.strip()

        # 1. Classification
        predicted_category = self.classifier.predict(
            [question]
        )[0]

        # Get classification confidence
        probabilities = self.classifier.predict_proba(
            [question]
        )[0]

        confidence = float(max(probabilities))

        # 2. Technical entity extraction
        entities = extract_entities(question)

        # 3. Similarity search
        similar_questions = self.search_engine.search(
            question,
            top_k=self.top_k
        )

        # 4. Prepare structured results
        result = {

            "submitted_issue": question,

            "classification": {
                "predicted_category": str(predicted_category),
                "confidence": round(confidence, 4)
            },

            "entities": entities,

            "similar_questions": similar_questions,

            "total_similar_questions": len(
                similar_questions
            )
        }

        return result


# Standalone testing
if __name__ == "__main__":

    devsage = DevSagePipeline(top_k=5)

    test_question = (
        "I'm getting ModuleNotFoundError when importing "
        "pandas in Python 3.10. "
        "My application uses Django."
    )

    result = devsage.analyze(test_question)

    print("\n========== DEVSAGE INVESTIGATION ==========")

    print("\nSubmitted Issue:")
    print(result["submitted_issue"])

    print("\nPredicted Category:")
    print(result["classification"]["predicted_category"])

    print(
        "Classification Confidence:",
        result["classification"]["confidence"]
    )

    print("\nExtracted Entities:")
    print(result["entities"])

    print("\nSimilar Questions:")

    for index, item in enumerate(
        result["similar_questions"],
        start=1
    ):

        print(f"\nResult {index}")
        print("Title:", item["title"])
        print("Similarity:", item["similarity"])
        print("Accepted Answer:", item["answer"])
        print("Source:", item["url"])

    print("\n==========================================")
