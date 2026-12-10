
import pandas as pd

df = pd.read_csv(
    "data/processed/stackoverflow_labeled.csv"
)

other = df[df["category"] == "Other"]

print("Questions labelled Other:", len(other))

for index, row in other.iterrows():
    print("\n" + "=" * 70)
    print("Title:", row["clean_title"])
    print("Tags:", row["tags"])
