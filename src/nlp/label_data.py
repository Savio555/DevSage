
import pandas as pd

TAG_CATEGORIES = {
    "Python Language & OOP": [
        "namespaces", "program-entry-point", "idioms",
        "magic-methods", "repr", "language-design",
        "default-parameters", "singleton", "metaclass",
        "base-class", "switch-statement",
        "python-typing", "oop", "python-internals",
        "slots", "syntax", "decorator", "class",
        "function", "lambda", "yield", "slicing",
        "comprehension", "generator",
        "slice", "ellipsis", "indentation",
        "python-2.x", "nonetype", "serialization", "methods"
    ],

    "Data Structures & Algorithms": [
        "list", "dictionary", "tuple", "set",
        "array", "collections", "algorithm",
        "permutation", "combinatorics", "recursion",
        "iteration", "list-comprehension", "map-function",
        "for-loop", "iterator", "iterable"
    ],

    "Data Processing & Visualization": [
        "pandas", "dataframe", "numpy", "csv",
        "matplotlib", "seaborn", "plot", "text-parsing", "concatenation"
    ],

    "Types & Formatting": [
        "string", "integer", "floating-point",
        "type-conversion", "bytes", "unicode",
        "number-formatting"
    ],

    "Imports & Environment": [
        "pip", "virtualenv", "python-import",
        "pypi", "python-packaging", "requirements.txt",
        "python-module", "python-requests", "yaml",
        "urllib", "urllib2", "urllib3", "module-version", "package-version"
    ],

    "Files & Operating System": [
        "file-io", "file", "file-handling",
        "python-os", "text-files", "path",
        "filename", "file-extension",
        "pathlib", "os.path", "directory",
        "file-rename", "home-directory",
        "working-directory", "cross-platform",
        "operating-system"
    ],

    "Errors & Debugging": [
        "exception", "traceback", "debugging",
        "error-handling"
    ],

    "Web & Frameworks": [
        "flask", "django", "django-queryset",
        "http", "web"
    ],

    "Testing & Concurrency": [
        "unit-testing", "testing",
        "multithreading", "python-multithreading"
    ],

    "Date & Time": [
        "datetime", "date", "time",
        "timezone", "python-datetime", "pytz", "performance",
        "optimization", "profiling",
        "time-complexity", "jit", "pypy", "cpython"
    ],

    "CLI, Networking & Utilities": [
        "printing", "stderr", "termination",
        "argparse", "signals", "network-programming",
        "ip-address", "uuid", "guid",
        "python-3.x"
    ]
}


def assign_category(tags):

    if not isinstance(tags, str):
        return "Other"

    question_tags = {
        tag.strip().lower()
        for tag in tags.split(",")
    }

    for category, category_tags in TAG_CATEGORIES.items():
        if question_tags.intersection(category_tags):
            return category

    return "Other"


def main():

    df = pd.read_csv(
        "data/processed/stackoverflow_processed.csv"
    )

    df["category"] = df["tags"].apply(assign_category)

    output_path = "data/processed/stackoverflow_labeled.csv"

    df.to_csv(output_path, index=False)

    print("\nCategory distribution:")
    print(df["category"].value_counts())

    print("\nTotal records:", len(df))
    print("Unique categories:", df["category"].nunique())

    print("\nRemaining Other questions:")

    other = df[df["category"] == "Other"]

    for _, row in other.iterrows():
        print("-", row["clean_title"], "|", row["tags"])

    print("\nSaved to:", output_path)


if __name__ == "__main__":
    main()
