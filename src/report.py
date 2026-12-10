
def build_report(result, min_similarity=0.15):

    """
    Build a structured troubleshooting report.

    Retrieved answers are treated as evidence, not
    automatically verified solutions.
    """

    issue = result["submitted_issue"]
    classification = result["classification"]
    entities = result["entities"]
    similar_questions = result["similar_questions"]

    # Separate potentially useful matches from weak matches
    relevant_matches = [
        item for item in similar_questions
        if item["similarity"] >= min_similarity
    ]

    weak_matches = [
        item for item in similar_questions
        if item["similarity"] < min_similarity
    ]

    # Evidence-based suggestions
    suggestions = []

    if relevant_matches:
        suggestions.append(
            "Review the accepted answers from the "
            "higher-similarity Stack Overflow matches. "
            "Check whether their problem context matches "
            "the submitted issue before applying a solution."
        )
    else:
        suggestions.append(
            "No sufficiently similar evidence was found "
            "in the current dataset. Avoid applying the "
            "retrieved answers as solutions without "
            "independent verification."
        )

    return {

        "submitted_issue": issue,

        "predicted_category": classification[
            "predicted_category"
        ],

        "classification_confidence": classification[
            "confidence"
        ],

        "technical_entities": entities,

        "similar_issues": similar_questions,

        "evidence": {
            "relevant_matches": relevant_matches,
            "weak_matches": weak_matches,
            "minimum_similarity_threshold": min_similarity
        },

        "troubleshooting_suggestions": suggestions,

        "evidence_status": (
            "Potentially relevant evidence found"
            if relevant_matches
            else "Insufficient relevant evidence"
        )
    }
