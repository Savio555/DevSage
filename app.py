
import streamlit as st

from src.pipeline import DevSagePipeline
from src.report import build_report


# --------------------------------
# PAGE CONFIGURATION
# --------------------------------

st.set_page_config(
    page_title="DevSage | Technical Issue Intelligence",
    page_icon="🧠",
    layout="wide"
)


# --------------------------------
# CUSTOM STYLING
# --------------------------------

st.markdown("""
<style>

    .main-title {
        font-size: 2.5rem;
        font-weight: 750;
        margin-bottom: 0;
    }

    .subtitle {
        color: #9CA3AF;
        font-size: 1rem;
        margin-top: 5px;
    }

    .section-title {
        font-size: 1.3rem;
        font-weight: 650;
        margin-top: 20px;
    }

    .stMetric {
        background-color: rgba(128,128,128,0.08);
        padding: 15px;
        border-radius: 10px;
    }

</style>
""", unsafe_allow_html=True)


# --------------------------------
# LOAD PIPELINE
# --------------------------------

@st.cache_resource
def load_pipeline():

    return DevSagePipeline(top_k=5)


# --------------------------------
# HEADER
# --------------------------------

st.markdown(
    '<div class="main-title">🧠 DevSage</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">'
    'AI-Powered Technical Issue Intelligence '
    '& Root Cause Investigation Platform'
    '</div>',
    unsafe_allow_html=True
)

st.divider()


# --------------------------------
# SIDEBAR
# --------------------------------

with st.sidebar:

    st.title("DevSage")

    st.caption("Technical Issue Intelligence")

    st.divider()

    st.markdown("### How it works")

    st.markdown("""
    1. Submit a programming issue.
    2. Predict the issue category.
    3. Extract technical entities.
    4. Find similar Stack Overflow questions.
    5. Review accepted answers.
    6. Generate an investigation report.
    """)

    st.divider()

    st.markdown("### Technologies")

    st.markdown("""
    - Python
    - Scikit-learn
    - TF-IDF
    - Logistic Regression
    - Rule-based NER
    - Cosine Similarity
    - Streamlit
    """)

    st.divider()

    st.caption("DevSage MVP | Local ML Pipeline")


# --------------------------------
# ISSUE INPUT
# --------------------------------

st.markdown(
    '<div class="section-title">Describe your technical issue</div>',
    unsafe_allow_html=True
)

with st.form("issue_form"):

    question = st.text_area(
        "Technical issue",
        placeholder=(
            "Example: I'm getting ModuleNotFoundError "
            "when importing pandas in Python 3.10..."
        ),
        height=150,
        label_visibility="collapsed"
    )

    submitted = st.form_submit_button(
        "🔍 Investigate Issue",
        use_container_width=True,
        type="primary"
    )


# --------------------------------
# RUN INVESTIGATION
# --------------------------------

if submitted:

    if not question.strip():

        st.warning("Please enter a technical issue.")

    else:

        try:

            with st.spinner(
                "Analyzing your technical issue..."
            ):

                pipeline = load_pipeline()

                result = pipeline.analyze(question)

                report = build_report(result)

                st.session_state["devsage_report"] = report

        except Exception as error:

            st.error(f"Investigation failed: {error}")


# --------------------------------
# DISPLAY RESULTS
# --------------------------------

if "devsage_report" in st.session_state:

    report = st.session_state["devsage_report"]

    st.divider()

    st.header("Investigation Results")

    # Submitted issue
    st.markdown("### Submitted Issue")

    st.info(report["submitted_issue"])

    # Classification
    st.markdown("### 1. Problem Classification")

    col1, col2 = st.columns(2)

    with col1:

        st.metric(
            "Predicted Category",
            report["predicted_category"]
        )

    with col2:

        st.metric(
            "Classification Confidence",
            f"{report['classification_confidence']:.2%}"
        )

    st.caption(
        "Confidence represents the model's predicted "
        "probability, not a guarantee of correctness."
    )

    # NER
    st.divider()

    st.markdown("### 2. Technical Entity Extraction")

    entities = report["technical_entities"]

    col1, col2 = st.columns(2)

    with col1:

        st.markdown("**Programming Languages**")
        st.write(
            entities["languages"] or "None detected"
        )

        st.markdown("**Software Versions**")
        st.write(
            entities["versions"] or "None detected"
        )

        st.markdown("**Detected Errors**")
        st.write(
            entities["errors"] or "None detected"
        )

    with col2:

        technologies = entities["technologies"]

        for category, items in technologies.items():

            st.markdown(
                f"**{category.capitalize()}**"
            )

            st.write(items or "None detected")

    # Similarity evidence
    st.divider()

    st.markdown("### 3. Similar Stack Overflow Issues")

    evidence = report["evidence"]

    st.write(
        f"Potentially relevant matches: "
        f"{len(evidence['relevant_matches'])}"
    )

    st.write(
        f"Weak matches: {len(evidence['weak_matches'])}"
    )

    st.caption(
        "Similarity scores are retrieval scores, "
        "not verified relevance probabilities."
    )

    matches = report["similar_issues"]

    if not matches:

        st.warning(
            "No similar questions were found."
        )

    else:

        relevant_ids = {
            str(item["question_id"])
            for item in evidence["relevant_matches"]
        }

        for index, item in enumerate(matches, start=1):

            question_id = str(item["question_id"])

            is_relevant = question_id in relevant_ids

            label = (
                "Potentially relevant"
                if is_relevant
                else "Weak match"
            )

            with st.expander(
                f"{index}. {item['title']} | "
                f"Similarity: {item['similarity']:.4f} | "
                f"{label}"
            ):

                st.markdown("**Original Question**")

                st.write(item["question"])

                st.markdown("**Accepted Answer**")

                answer = item["answer"]

                if answer and str(answer).lower() != "nan":

                    st.write(answer)

                else:

                    st.info(
                        "No accepted answer available."
                    )

                url = item["url"]

                if url and str(url).startswith("https://"):

                    st.link_button(
                        "Open Original Stack Overflow Question",
                        url
                    )

    # Troubleshooting suggestions
    st.divider()

    st.markdown("### 4. Troubleshooting Report")

    status = report["evidence_status"]

    if status == "Insufficient relevant evidence":

        st.warning(status)

    else:

        st.success(status)

    for suggestion in report[
        "troubleshooting_suggestions"
    ]:

        st.write("•", suggestion)

    st.caption(
        "Suggestions are based on available retrieval evidence. "
        "DevSage does not claim that retrieved answers "
        "have been independently verified."
    )

    # Raw structured report
    with st.expander("View complete investigation data"):

        st.json(report)


# --------------------------------
# FOOTER
# --------------------------------

st.divider()

st.caption(
    "DevSage | AI-Powered Technical Issue Intelligence "
    "Platform | MVP Version"
)
