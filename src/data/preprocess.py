
import re
import html
from bs4 import BeautifulSoup


def clean_html(text):
    """Remove HTML tags and decode HTML entities."""

    if not isinstance(text, str):
        return ""

    # Decode HTML entities
    text = html.unescape(text)

    # Parse HTML
    soup = BeautifulSoup(text, "html.parser")

    # Remove script and style elements
    for element in soup(["script", "style"]):
        element.decompose()

    # Extract readable text
    return soup.get_text(separator=" ", strip=True)



def extract_code(text):
    """Extract complete code blocks, excluding inline code."""

    if not isinstance(text, str):
        return []

    soup = BeautifulSoup(text, "html.parser")

    code_blocks = []

    for pre in soup.find_all("pre"):
        code = pre.find("code")

        if code:
            code_blocks.append(code.get_text())
        else:
            code_blocks.append(pre.get_text())

    return code_blocks



def normalize_text(text):
    """Normalize whitespace without removing technical symbols."""

    if not isinstance(text, str):
        return ""

    text = re.sub(r"\s+", " ", text)

    return text.strip()


def preprocess_text(text):
    """Complete text preprocessing pipeline."""

    cleaned = clean_html(text)
    normalized = normalize_text(cleaned)

    return normalized
