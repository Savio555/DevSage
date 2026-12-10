
import re



def extract_versions(text):

    """
    Extract versions associated with programming languages,
    libraries and frameworks.
    """

    software_names = [
        "Python",
        "JavaScript",
        "Java",
        "Node.js",
        "PHP",
        "Django",
        "Flask",
        "FastAPI",
        "TensorFlow",
        "PyTorch",
        "Pandas",
        "NumPy",
        "React"
    ]

    pattern = (
        r"\b("
        + "|".join(re.escape(name) for name in software_names)
        + r")\s+v?(\d+(?:\.\d+)*)\b"
    )

    matches = re.finditer(
        pattern,
        text,
        flags=re.IGNORECASE
    )

    versions = []

    for match in matches:
        versions.append({
            "software": match.group(1),
            "version": match.group(2)
        })

    return versions


def extract_errors(text):

    """
    Extract common programming error types.
    """

    errors = [
        "ModuleNotFoundError",
        "ImportError",
        "TypeError",
        "ValueError",
        "AttributeError",
        "NameError",
        "IndexError",
        "KeyError",
        "FileNotFoundError",
        "SyntaxError",
        "RuntimeError",
        "ZeroDivisionError",
        "PermissionError",
        "ConnectionError",
        "TimeoutError",
        "MemoryError",
        "AssertionError"
    ]

    found_errors = []

    for error in errors:

        pattern = (
            r"(?<!\w)"
            + re.escape(error)
            + r"(?!\w)"
        )

        if re.search(pattern, text, flags=re.IGNORECASE):
            found_errors.append(error)

    return found_errors



def extract_languages(text):

    """
    Extract programming language names.
    """

    languages = [
        "Python",
        "JavaScript",
        "TypeScript",
        "Java",
        "C++",
        "C#",
        "PHP",
        "Ruby",
        "Go",
        "Rust",
        "Swift",
        "Kotlin",
        "R",
        "SQL"
    ]

    found_languages = []

    for language in languages:

        pattern = r"(?<!\w)" + re.escape(language) + r"(?!\w)"

        if re.search(pattern, text, flags=re.IGNORECASE):
            found_languages.append(language)

    return found_languages


def extract_technologies(text):

    """
    Extract popular Python libraries,
    frameworks and databases.
    """

    technologies = {
        "libraries": [
            "pandas",
            "numpy",
            "tensorflow",
            "pytorch",
            "scikit-learn",
            "matplotlib",
            "seaborn",
            "opencv",
            "requests",
            "beautifulsoup",
            "transformers"
        ],

        "tools": [
            "pip",
            "conda",
            "jupyter",
            "vs code",
            "git",
            "docker",
            "ollama"
        ],

        "frameworks": [
            "django",
            "flask",
            "fastapi",
            "streamlit",
            "react",
            "angular",
            "vue"
        ],

        "databases": [
            "mysql",
            "postgresql",
            "mongodb",
            "sqlite",
            "redis"
        ]
    }

    found = {}

    for category, items in technologies.items():

        found[category] = []

        for item in items:

            pattern = (
                r"(?<!\w)"
                + re.escape(item)
                + r"(?!\w)"
            )

            if re.search(pattern, text, flags=re.IGNORECASE):
                found[category].append(item)

    return found


def extract_entities(text):

    """
    Unified technical entity extraction pipeline.
    """

    entities = {
        "languages": extract_languages(text),
        "versions": extract_versions(text),
        "technologies": extract_technologies(text),
        "errors": extract_errors(text)
    }

    return entities


if __name__ == "__main__":

    question = (
        "I'm getting ModuleNotFoundError when importing pandas "
        "in Python 3.10. My project uses Django 5.0, "
        "TensorFlow 2.15 and PostgreSQL. "
        "I also encountered TypeError."
    )

    print("Input:", question)

    print("\nExtracted Entities:")
    print(extract_entities(question))

    print("\nErrors:")
    print(extract_errors(question))

    print("\nLanguages:")
    print(extract_languages(question))

    print("\nVersions:")
    print(extract_versions(question))

    print("\nTechnologies:")
    print(extract_technologies(question))
