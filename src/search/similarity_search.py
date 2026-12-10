
import pandas as pd

from pathlib import Path
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from src.nlp.ner import extract_entities


PROJECT_ROOT = Path(__file__).resolve().parents[2]

DATASET_PATH = (
    PROJECT_ROOT
    / "data"
    / "processed"
    / "stackoverflow_expanded_processed.csv"
)


class SimilaritySearch:

    def __init__(self):

        self.df = pd.read_csv(DATASET_PATH)

        self.documents = (
            self.df["clean_title"].fillna("")
            + " "
            + self.df["clean_question"].fillna("")
        ).tolist()

        # Word-level TF-IDF
        self.word_vectorizer = TfidfVectorizer(
            stop_words="english",
            ngram_range=(1, 2),
            max_features=10000,
            sublinear_tf=True
        )

        self.word_matrix = self.word_vectorizer.fit_transform(
            self.documents
        )

        # Character-level TF-IDF
        self.char_vectorizer = TfidfVectorizer(
            analyzer="char_wb",
            ngram_range=(3, 5),
            max_features=10000,
            sublinear_tf=True
        )

        self.char_matrix = self.char_vectorizer.fit_transform(
            self.documents
        )

        # Extract technical entities once
        self.document_entities = [
            self._get_entity_set(document)
            for document in self.documents
        ]

        self.title_vectorizer = TfidfVectorizer(
            stop_words="english",
            ngram_range=(1, 2),
            max_features=5000,
            sublinear_tf=True
        )

        self.title_matrix = self.title_vectorizer.fit_transform(
            self.df["clean_title"].fillna("")
        )

        print(f"Loaded {len(self.df)} technical questions.")
        print("Hybrid retrieval initialized successfully.")

    @staticmethod
    def _get_entity_set(text):

        entities = extract_entities(text)

        result = set()

        result.update(entities.get("languages", []))
        result.update(entities.get("errors", []))

        for version in entities.get("versions", []):
            result.add(version["software"])

        for category in entities.get("technologies", {}).values():
            result.update(category)

        return {str(item).lower() for item in result}

    def search(self, query, top_k=5):

        if not isinstance(query, str) or not query.strip():
            raise ValueError("Search query cannot be empty.")

        # Word similarity
        word_query = self.word_vectorizer.transform([query])

        word_scores = cosine_similarity(
            word_query,
            self.word_matrix
        ).flatten()

        # Character similarity
        char_query = self.char_vectorizer.transform([query])

        char_scores = cosine_similarity(
            char_query,
            self.char_matrix
        ).flatten()

        # Title similarity
        title_query = self.title_vectorizer.transform([query])

        title_scores = cosine_similarity(
            title_query,
            self.title_matrix
        ).flatten()

        # Technical entity matching
        query_entities = self._get_entity_set(query)

        entity_scores = []

        for document_entities in self.document_entities:

            if not query_entities:
                entity_scores.append(0.0)
                continue

            matched = query_entities.intersection(document_entities)

            score = len(matched) / len(query_entities)

            entity_scores.append(score)

        entity_scores = pd.Series(entity_scores).to_numpy()

        # Hybrid score
        final_scores = (
            0.45 * word_scores
            + 0.15 * char_scores
            + 0.20 * entity_scores
            + 0.20 * title_scores
        )

        top_indices = final_scores.argsort()[::-1][:top_k]

        results = []

        for index in top_indices:

            row = self.df.iloc[index]

            results.append({
                "question_id": row["question_id"],
                "title": row["title"],
                "question": row["clean_question"],
                "answer": row["clean_answer"],
                "similarity": round(
                    float(final_scores[index]), 4
                ),
                "url": row["question_url"]
            })

        return results
