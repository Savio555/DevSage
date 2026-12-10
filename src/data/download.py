
import requests
import pandas as pd
import time
from pathlib import Path

BASE_URL = "https://api.stackexchange.com/2.3"

OUTPUT_PATH = Path("data/raw/stackoverflow_python.csv")


def fetch_questions(pages=5):
    session = requests.Session()
    records = []

    for page in range(1, pages + 1):

        print(f"Fetching question page {page}/{pages}...")

        url = f"{BASE_URL}/questions"

        params = {
            "site": "stackoverflow",
            "tagged": "python",
            "sort": "votes",
            "order": "desc",
            "pagesize": 100,
            "page": page,
            "filter": "withbody"
        }

        response = session.get(
            url,
            params=params,
            timeout=30
        )

        response.raise_for_status()
        data = response.json()

        if "error_message" in data:
            raise RuntimeError(data["error_message"])

        questions = data.get("items", [])

        # Keep only questions with accepted answers
        accepted_questions = [
            q for q in questions
            if q.get("accepted_answer_id")
        ]

        answer_ids = [
            str(q["accepted_answer_id"])
            for q in accepted_questions
        ]

        answers_by_id = {}

        # Fetch accepted answers in batches
        if answer_ids:

            ids = ";".join(answer_ids)

            answer_url = f"{BASE_URL}/answers/{ids}"

            answer_response = session.get(
                answer_url,
                params={
                    "site": "stackoverflow",
                    "filter": "withbody"
                },
                timeout=30
            )

            answer_response.raise_for_status()

            answer_data = answer_response.json()

            answers_by_id = {
                a["answer_id"]: a
                for a in answer_data.get("items", [])
            }

        for q in accepted_questions:

            answer = answers_by_id.get(
                q["accepted_answer_id"]
            )

            if not answer:
                continue

            records.append({
                "question_id": q["question_id"],
                "title": q.get("title", ""),
                "question_body": q.get("body", ""),
                "tags": q.get("tags", []),
                "accepted_answer": answer.get("body", ""),
                "answer_score": answer.get("score", 0),
                "question_score": q.get("score", 0),
                "creation_date": q.get("creation_date"),
                "question_url": q.get("link", ""),
                "answer_id": answer["answer_id"],
                "answer_url": answer.get("link", "")
            })

        if not data.get("has_more"):
            break

        time.sleep(1)

    return records


def main():

    OUTPUT_PATH.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    records = fetch_questions(pages=5)

    df = pd.DataFrame(records)

    if df.empty:
        print("No records collected.")
        return

    df["tags"] = df["tags"].apply(
        lambda tags: ",".join(tags)
    )

    df.to_csv(
        OUTPUT_PATH,
        index=False,
        encoding="utf-8-sig"
    )

    print("\nDataset collection completed!")
    print(f"Total records: {len(df)}")
    print(f"Saved to: {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
