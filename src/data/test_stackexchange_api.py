
import json
import urllib.parse
import urllib.request
import urllib.error
import html


BASE_URL = "https://api.stackexchange.com/2.3"


def api_request(endpoint, params):

    url = f"{BASE_URL}/{endpoint}?" + urllib.parse.urlencode(params)

    request = urllib.request.Request(
        url,
        headers={"User-Agent": "DevSage-Research/1.0"}
    )

    try:
        with urllib.request.urlopen(request, timeout=30) as response:
            data = json.loads(response.read().decode("utf-8"))

        if "error_message" in data:
            raise RuntimeError(data["error_message"])

        return data

    except urllib.error.HTTPError as error:
        print("HTTP Error:", error.code)
        print(error.read().decode("utf-8", errors="replace"))
        raise

    except urllib.error.URLError as error:
        print("Connection Error:", error.reason)
        raise



def main():

    print("\n========== DEVSAGE API TEST ==========")

    # Fetch questions
    question_data = api_request(
        "search/advanced",
        {
            "site": "stackoverflow",
            "tagged": "python",
            "accepted": "true",
            "sort": "votes",
            "order": "desc",
            "pagesize": 5,
            "filter": "withbody"
        }
    )

    questions = question_data.get("items", [])

    print("Questions received:", len(questions))

    if not questions:
        print("No questions returned.")
        return

    # Collect exact accepted answer IDs
    accepted_ids = [
        str(question["accepted_answer_id"])
        for question in questions
        if question.get("accepted_answer_id")
    ]

    print("\nExpected accepted answer IDs:", accepted_ids)

    if not accepted_ids:
        print("No accepted answer IDs found.")
        return

    # Request the exact answers using their IDs
    print("\nFetching exact accepted answers...")

    answer_data = api_request(
        "answers/" + ";".join(accepted_ids),
        {
            "site": "stackoverflow",
            "filter": "withbody",
            "pagesize": 100
        }
    )

    answers = answer_data.get("items", [])

    answer_lookup = {
        str(answer["answer_id"]): answer
        for answer in answers
    }

    print("Answers received:", len(answers))

    # Display results
    print("\n========== VERIFIED RESULTS ==========")

    for index, question in enumerate(questions, start=1):

        answer_id = str(question.get("accepted_answer_id", ""))
        answer = answer_lookup.get(answer_id)

        print(f"\nQuestion {index}")
        print("Title:", html.unescape(question["title"]))
        print("Question ID:", question["question_id"])
        print("Accepted answer ID:", answer_id)

        if answer:

            print("Accepted answer verified:", answer.get("is_accepted"))

            answer_body = html.unescape(
                answer.get("body", "")
            )

            print("Answer preview:", answer_body[:400])

        else:
            print("Accepted answer: MISSING")
            print("Expected answer ID:", answer_id)

    print("\nAPI quota remaining:", answer_data.get("quota_remaining"))
    print("\n========== TEST COMPLETED ==========")


if __name__ == "__main__":
    main()
