import pandas as pd

df = pd.read_csv("data/raw/stackoverflow_python.csv")

print("Dataset shape:", df.shape)

print("\nColumns:")
print(df.columns.tolist())

print("\nFirst 3 questions:")
print(df[["title", "question_score", "answer_score"]].head(3))

print("\nMissing values:")
print(df.isnull().sum())