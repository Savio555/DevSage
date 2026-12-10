
import pandas as pd
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[2]

DATASET_PATH = (
    PROJECT_ROOT
    / "data"
    / "processed"
    / "stackoverflow_processed.csv"
)

df = pd.read_csv(DATASET_PATH)

# Combine available question fields for searching
df["search_text"] = (
    df["title"].fillna("")
    + " "
    + df["question_body"].fillna("")
    + " "
    + df["clean_answer"].fillna("")
).str.lower()

checks = {
    "ModuleNotFoundError": "module not found|modulenotfounderror",
    "Missing package/import": "no module named|cannot import name|importerror",
    "Pandas installation": "pandas.*install|install.*pandas",
    "Django imports": "django.*import|import.*django",
    "Python environments": "virtualenv|venv|pip install|pythonpath",
}

print("\n========== DATASET COVERAGE ==========")
print("Total questions:", len(df))

for label, pattern in checks.items():

    matches = df[
        df["search_text"].str.contains(
            pattern,
            regex=True,
            na=False
        )
    ]

    print(f"\n{label}: {len(matches)} matches")

    for _, row in matches.head(5).iterrows():
        print("-", row["title"])

print("\n=====================================")
