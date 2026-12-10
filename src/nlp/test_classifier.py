import joblib

model = joblib.load(
    "data/processed/devsage_classifier.joblib"
)

questions = [
    "How can I remove duplicate rows from a Pandas DataFrame?",
    "How do I install a Python package using pip?",
    "How can I read a text file in Python?",
    "How do I reverse a list in Python?"
]

predictions = model.predict(questions)

for question, prediction in zip(questions, predictions):
    print("\nQuestion:", question)
    print("Predicted category:", prediction)