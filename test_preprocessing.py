
import pandas as pd

from src.data.preprocess import (
    preprocess_text,
    extract_code
)

df = pd.read_csv("data/raw/stackoverflow_python.csv")

# Select first question
question = df.loc[0, "question_body"]

# Clean the question
cleaned_question = preprocess_text(question)

# Extract code separately
code_snippets = extract_code(question)

print("\nCLEANED QUESTION:")
print(cleaned_question[:1000])

print("\nEXTRACTED CODE SNIPPETS:")
for i, code in enumerate(code_snippets, start=1):
    print(f"\nCode {i}:")
    print(code)

print("\nOriginal length:", len(question))
print("Cleaned length:", len(cleaned_question))
