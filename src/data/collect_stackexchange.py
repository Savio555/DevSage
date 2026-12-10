
import csv
import json
import re
import time
import html
import urllib.parse
import urllib.request
import urllib.error

from pathlib import Path
from html.parser import HTMLParser


# --------------------------------------------------
# CONFIGURATION
# --------------------------------------------------

PROJECT_ROOT = Path(__file__).resolve().parents[2]

OUTPUT_PATH = (
    PROJECT_ROOT
    / "data"
    / "raw"
    / "stackoverflow_expanded.csv"
)

BASE_URL = "https://api.stackexchange.com/2.3"

SEARCH_TAGS = [
    "python",
    "pandas",
    "numpy",
    "django",
    "flask",
    "pip",
    "virtualenv",
    "sqlalchemy",
    "tensorflow",
    "pytorch",
    "matplotlib",
    "requests",
    "python-3.x",
    "scikit-learn",
    "jupyter"
]

PAGES_PER_TAG = 2
MAX_QUESTIONS = 1500
PAGE_SIZE = 100

REQUEST_DELAY = 0.3


# --------------------------------------------------
# HTML CLEANING
# --------------------------------------------------

class HTMLTextParser(HTMLParser):

    def __init__(self):

        super().__init__(convert_charrefs=True)

        self.text_parts = []
        self.skip_depth = 0

    def handle_starttag(self, tag, attrs):

        if tag in ("script", "style"):
            self.skip_depth += 1

        if tag in (
            "p", "br", "div", "li",
            "pre", "h1", "h2", "h3",
            "tr"
        ):
            self.text_parts.append("\n")

    def handle_endtag(self, tag):

        if tag in ("script", "style") and self.skip_depth:
            self.skip_depth -= 1

        if tag in (
            "p", "div", "li",
            "pre", "h1", "h2", "h3",
            "tr"
        ):
            self.text_parts.append("\n")

    def handle_data(self, data):

        if not self.skip_depth:
            self.text_parts.append(data)


def clean_html(raw_html):

    if not raw_html:
        return ""

    parser = HTMLTextParser()

    parser.feed(html.unescape(raw_html))

    text = "".join(parser.text_parts)

    text = re.sub(r"[ \t]+", " ", text)
    text = re.sub(r"\n\s*\n+", "\n", text)

    return text.strip()


# --------------------------------------------------
# API REQUEST
# --------------------------------------------------

def api_request(endpoint, params):

    url = (
        f"{BASE_URL}/{endpoint}?"
        + urllib.parse.urlencode(params)
    )

    request = urllib.request.Request(
        url,
        headers={
            "User-Agent": "DevSage-Research/1.0"
        }
    )

    try:

        with urllib.request.urlopen(
            request,
            timeout=30
        ) as response:

            data = json.loads(
                response.read().decode("utf-8")
            )

        if "error_message" in data:
            raise RuntimeError(data["error_message"])

        remaining = data.get("quota_remaining")

        if remaining is not None:
            print("API quota remaining:", remaining)

        backoff = data.get("backoff", 0)

        if backoff:
            print(f"API requested backoff: {backoff} seconds")
            time.sleep(backoff)

        time.sleep(REQUEST_DELAY)

        return data

    except urllib.error.HTTPError as error:

        print("HTTP Error:", error.code)
        print(error.read().decode("utf-8", errors="replace"))

        raise

    except urllib.error.URLError as error:

        print("Connection Error:", error.reason)

        raise


# --------------------------------------------------
# FETCH QUESTIONS
# --------------------------------------------------

def fetch_questions():

    collected = {}

    print("\n========== FETCHING QUESTIONS ==========")

    for tag in SEARCH_TAGS:

        if len(collected) >= MAX_QUESTIONS:
            break

        print(f"\nSearching tag: {tag}")

        for page in range(1, PAGES_PER_TAG + 1):

            if len(collected) >= MAX_QUESTIONS:
                break

            data = api_request(
                "search/advanced",
                {
                    "site": "stackoverflow",
                    "tagged": tag,
                    "accepted": "true",
                    "sort": "votes",
                    "order": "desc",
                    "pagesize": PAGE_SIZE,
                    "page": page,
                    "filter": "withbody"
                }
            )

            questions = data.get("items", [])

            print(
                f"Page {page}: "
                f"{len(questions)} questions"
            )

            for question in questions:

                question_id = question["question_id"]

                if question_id not in collected:

                    collected[question_id] = question

                if len(collected) >= MAX_QUESTIONS:
                    break

            if not data.get("has_more"):
                break

    print("\nUnique questions collected:", len(collected))

    return list(collected.values())


# --------------------------------------------------
# FETCH ACCEPTED ANSWERS
# --------------------------------------------------

def fetch_accepted_answers(questions):

    print("\n========== FETCHING ACCEPTED ANSWERS ==========")

    answer_ids = [
        str(question["accepted_answer_id"])
        for question in questions
        if question.get("accepted_answer_id")
    ]

    answer_lookup = {}

    # Stack Exchange accepts batches of up to 100 IDs
    for start in range(0, len(answer_ids), 100):

        batch = answer_ids[start:start + 100]

        endpoint = "answers/" + ";".join(batch)

        data = api_request(
            endpoint,
            {
                "site": "stackoverflow",
                "filter": "withbody",
                "pagesize": 100
            }
        )

        for answer in data.get("items", []):

            if answer.get("is_accepted"):

                answer_lookup[str(answer["answer_id"])] = answer

        print(
            "Verified answers:",
            len(answer_lookup),
            "/",
            len(answer_ids)
        )

    return answer_lookup


# --------------------------------------------------
# BUILD DATASET
# --------------------------------------------------

def build_dataset(questions, answers):

    records = []

    for question in questions:

        accepted_id = str(
            question.get("accepted_answer_id", "")
        )

        answer = answers.get(accepted_id)

        # Never save a question without its verified answer
        if not answer:
            continue

        question_body = clean_html(
            question.get("body", "")
        )

        answer_body = clean_html(
            answer.get("body", "")
        )

        title = html.unescape(
            question.get("title", "")
        )

        tags = ";".join(
            question.get("tags", [])
        )

        records.append({

            "question_id": question["question_id"],

            "title": title,

            "question_body": question_body,

            "tags": tags,

            "accepted_answer": answer_body,

            "question_url": question.get("link", ""),

            "score": question.get("score", 0),

            "answer_id": answer["answer_id"],

            "accepted_answer_score": answer.get("score", 0)

        })

    return records


# --------------------------------------------------
# SAVE DATASET
# --------------------------------------------------

def save_dataset(records):

    OUTPUT_PATH.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    if not records:
        print("No verified records to save.")
        return

    fieldnames = list(records[0].keys())

    with open(
        OUTPUT_PATH,
        "w",
        newline="",
        encoding="utf-8-sig"
    ) as file:

        writer = csv.DictWriter(
            file,
            fieldnames=fieldnames
        )

        writer.writeheader()
        writer.writerows(records)

    print("\nDataset saved successfully!")
    print("Location:", OUTPUT_PATH)
    print("Total verified records:", len(records))


# --------------------------------------------------
# MAIN
# --------------------------------------------------

def main():

    print("\n========================================")
    print("       DEVSAGE DATA COLLECTION")
    print("========================================")

    questions = fetch_questions()

    if not questions:
        print("No questions collected.")
        return

    answers = fetch_accepted_answers(questions)

    records = build_dataset(
        questions,
        answers
    )

    save_dataset(records)

    print("\n========== COLLECTION SUMMARY ==========")

    print("Questions fetched:", len(questions))
    print("Accepted answers retrieved:", len(answers))
    print("Final verified records:", len(records))

    print("\nCollection completed.")


if __name__ == "__main__":
    main()
