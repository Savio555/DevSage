
import pandas as pd
from collections import Counter

df = pd.read_csv("data/processed/stackoverflow_processed.csv")

tag_counter = Counter()

for tags in df["tags"].dropna():
    for tag in tags.split(","):
        tag_counter[tag.strip()] += 1

print("\nTotal unique tags:", len(tag_counter))

print("\nTop 30 tags:")

for tag, count in tag_counter.most_common(30):
    print(f"{tag:<25} {count}")

print("\nSample question titles:")

for title in df["clean_title"].head(10):
    print("-", title)
