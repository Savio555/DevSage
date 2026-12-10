# DevSage

### AI-Powered Technical Issue Intelligence & Root Cause Investigation Platform

DevSage is an NLP-powered application that analyzes programming-related
technical issues, identifies important technical entities, retrieves
similar Stack Overflow questions, and presents an evidence-based
troubleshooting report through a Streamlit dashboard.

The project is designed as a practical demonstration of applied NLP,
information retrieval, machine learning, and end-to-end application
development.

## Features

-   **Issue classification:** Predicts a technical issue category using
    a TF-IDF and Logistic Regression pipeline.
-   **Technical entity extraction:** Identifies programming languages,
    software versions, libraries, frameworks, databases, tools, and
    error messages.
-   **Hybrid similarity search:** Combines word-level TF-IDF,
    character-level TF-IDF, title similarity, and technical-entity
    overlap to retrieve related questions.
-   **Accepted-answer retrieval:** Displays accepted answers associated
    with retrieved Stack Overflow questions.
-   **Troubleshooting report:** Organizes retrieved results as evidence
    and distinguishes stronger matches from weaker matches using a
    configurable similarity threshold.
-   **Interactive dashboard:** Provides a Streamlit interface for
    submitting issues and inspecting the analysis.

## Tech Stack

  Area                    Technologies
  ----------------------- ----------------------------------------------
  Language                Python
  Data processing         Pandas
  NLP preprocessing       BeautifulSoup, regular expressions
  Machine learning        Scikit-learn
  Classification          TF-IDF, Logistic Regression
  Information retrieval   Word and character TF-IDF, cosine similarity
  Entity extraction       Custom rule-based NER
  Model persistence       Joblib
  Dashboard               Streamlit
  Data source             Stack Exchange API / Stack Overflow

## System Architecture

``` text
                 User submits technical issue
                              |
                              v
                    Streamlit dashboard
                              |
                              v
                       DevSage pipeline
                              |
              +---------------+---------------+
              |               |               |
              v               v               v
        Issue classifier   Custom NER    Hybrid retrieval
        TF-IDF + Logistic   Languages,    Word TF-IDF
        Regression         versions,     Character TF-IDF
                           technologies  Title similarity
                           and errors    Entity overlap
              |               |               |
              +---------------+---------------+
                              |
                              v
                   Similar Stack Overflow
                    questions and answers
                              |
                              v
                   Evidence-based report
                              |
                              v
                    Results in dashboard
```

## Dataset

The current expanded dataset contains **1,500 unique Stack Overflow
questions** and their accepted answers.

The collected records include question titles, question bodies, tags,
accepted answers, question URLs, and score-related metadata. A processed
version is stored separately from the original dataset.

Dataset files used by the current retrieval implementation:

``` text
data/
├── raw/
│   ├── stackoverflow_python.csv
│   └── stackoverflow_expanded.csv
└── processed/
    ├── stackoverflow_processed.csv
    ├── stackoverflow_expanded_processed.csv
    └── devsage_classifier.joblib
```

The expanded dataset is currently used for similarity retrieval. The
classifier uses its separately prepared labelled dataset and saved
model.

## Project Structure

``` text
devsage/
├── app.py
├── README.md
├── requirements.txt
├── data/
│   ├── raw/
│   └── processed/
└── src/
    ├── data/
    │   ├── collect_stackexchange.py
    │   ├── preprocess.py
    │   ├── process_dataset.py
    │   └── process_expanded_dataset.py
    ├── nlp/
    │   ├── classifier.py
    │   ├── ner.py
    │   ├── train_and_save.py
    │   └── evaluate_ner.py
    ├── search/
    │   ├── similarity_search.py
    │   └── test_similarity.py
    ├── pipeline.py
    └── report.py
```

This is a representative structure; additional scripts and evaluation
files may also be present in the repository.

## Setup and Installation

### 1. Clone the repository

``` powershell
git clone <YOUR_GITHUB_REPOSITORY_URL>
cd devsage
```

### 2. Create a virtual environment

``` powershell
python -m venv .venv
```

### 3. Activate the environment

``` powershell
.\.venv\Scripts\Activate.ps1
```

If PowerShell blocks script execution, use an appropriate
execution-policy setting for your environment or activate the
environment from the VS Code terminal.

### 4. Install dependencies

``` powershell
pip install -r requirements.txt
```

### 5. Launch DevSage

``` powershell
python -m streamlit run app.py
```

Streamlit will provide a local URL in the terminal. Open that URL in
your browser.

> Ensure the required processed datasets and saved classifier model are
> present under `data/processed/` before launching the application. If
> they are not included in the repository, generate them using the
> corresponding scripts.

## Data Preparation

The data collection and processing scripts are available under
`src/data/`.

To collect the expanded Stack Overflow dataset:

``` powershell
python -m src.data.collect_stackexchange
```

To process the expanded dataset:

``` powershell
python -m src.data.process_expanded_dataset
```

The collector uses the Stack Exchange API. Respect the API's current
usage limits and the applicable Stack Exchange terms and attribution
requirements when collecting, storing, or redistributing data.

## Testing

Run the hybrid retrieval test:

``` powershell
python -m src.search.test_similarity
```

Run the complete pipeline with a sample issue:

``` powershell
python -c "from src.pipeline import DevSagePipeline; p=DevSagePipeline(); print(p.analyze('I am getting ModuleNotFoundError when importing pandas in Python 3.10. My application uses Django.'))"
```

Run the dashboard:

``` powershell
python -m streamlit run app.py
```

## Current Limitations

DevSage is a working MVP and should not be treated as an autonomous
debugging or root-cause diagnosis system.

-   Classification confidence can be low for some issues. Predictions
    require further evaluation and improved category coverage.
-   Retrieval returns similar questions, not guaranteed solutions.
    Similarity scores are ranking signals, not probabilities of
    correctness.
-   The current retrieval quality varies by issue type and dataset
    coverage.
-   Entity extraction is custom and rule-based; it may miss unfamiliar
    technologies, aliases, or less common error messages.
-   Code-aware retrieval and preservation of original code-block
    structure need further improvement.
-   The current dataset is Python-focused and has uneven coverage across
    technologies.
-   The troubleshooting report depends on the quality and relevance of
    retrieved evidence.

Always verify suggested troubleshooting steps against the original
source and the user's actual environment.

## Future Improvements

-   Build a manually reviewed retrieval evaluation set and measure
    Precision@K and Recall@K.
-   Evaluate classification with a held-out test set, macro F1,
    per-class precision/recall, and a confusion matrix.
-   Improve and balance category labels before retraining the
    classifier.
-   Preserve and index code blocks separately from prose.
-   Improve query understanding, filtering, and reranking using
    technical entities and error types.
-   Add source-aware explanations showing why each result was retrieved.
-   Add optional local LLM and retrieval-augmented generation (RAG)
    support after retrieval quality is evaluated.
-   Add automated tests, logging, and reproducible model/data
    versioning.

## Acknowledgements and Data Attribution

This project uses technical question and answer content obtained through
the Stack Exchange API from Stack Overflow. Stack Overflow content is
user-contributed and subject to the applicable Stack Exchange licensing
and attribution requirements. Consult the current Stack Exchange API
documentation and content licensing terms before redistributing dataset
content.

## Author

**Savio C Paul**

Developed as a portfolio project to explore Natural Language Processing,
machine learning, information retrieval, and practical AI application
development.
