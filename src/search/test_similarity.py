
from src.search.similarity_search import SimilaritySearch

search_engine = SimilaritySearch()

queries = [
    "ModuleNotFoundError when importing pandas in Python 3.10",
    "Django application import error",
    "How to create and activate a Python virtual environment"
]

for query in queries:

    print("\n" + "=" * 70)
    print("QUERY:", query)
    print("=" * 70)

    results = search_engine.search(query, top_k=5)

    for i, result in enumerate(results, start=1):

        print(f"\n{i}. {result['title']}")
        print("Score:", result["similarity"])
        print("URL:", result["url"])
