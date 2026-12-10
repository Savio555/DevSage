
import pandas as pd

df = pd.read_csv("data/raw/stackoverflow_python.csv")

# Display one complete question
print("\nQUESTION TITLE:")
print(df.loc[0, "title"])

print("\nQUESTION BODY:")
print(str(df.loc[0, "question_body"])[:1000])

print("\nACCEPTED ANSWER:")
print(str(df.loc[0, "accepted_answer"])[:1000])

print("\nTAGS:")
print(df.loc[0, "tags"])
