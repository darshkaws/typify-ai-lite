import re
import nltk
from nltk.sentiment import SentimentIntensityAnalyzer

# Ensure NLTK data exists
try:
    nltk.data.find("tokenizers/punkt")
except LookupError:
    nltk.download("punkt")
    nltk.download("vader_lexicon")

sia = SentimentIntensityAnalyzer()


def sanitize_input(input_string: str) -> str:
    """Sanitize user input for storage/analysis."""
    sanitized = re.sub(r"[^\w\s.,!?\'\"()\-:;@#&*]", "", input_string)
    return sanitized.strip()


def process_message_sentiment(message_content: str):
    """Calculate sentiment polarity for a message (demo)."""
    if len(message_content) < 5:
        return None

    scores = sia.polarity_scores(message_content)
    if scores["compound"] != 0:
        return f"{message_content} (Sentiment: {scores})"
    return None
