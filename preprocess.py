import re

def clean_text(text):
    """
    Clean text: Remove extra spaces, HTML tags, special characters.
    Handles encoding implicitly by working with Python string types safely.
    """
    if not text:
        return ""
    # Remove HTML tags using a basic regex
    clean_html = re.compile('<.*?>')
    text = re.sub(clean_html, ' ', str(text))
    # Remove excessive special characters but keep punctuation
    text = re.sub(r'[^\w\s.,!?\'"-]', '', text)
    # Remove multiple spaces/newlines
    text = re.sub(r'\s+', ' ', text).strip()
    return text

def truncate_text(text, max_length=1500):
    """
    Split long reviews or truncate them to fit inside LLM context limits easily.
    """
    if len(text) > max_length:
        return text[:max_length] + "..."
    return text
