import re
import string

# Minimal stop list — intentionally excludes spam signal words like
# "free", "win", "urgent", "offer", "click" that sklearn's list removes
_STOP_WORDS = {
    'a', 'an', 'the', 'and', 'or', 'but', 'in', 'on', 'at', 'to',
    'for', 'of', 'with', 'by', 'from', 'is', 'was', 'are', 'were',
    'be', 'been', 'being', 'have', 'has', 'had', 'do', 'does', 'did',
    'will', 'would', 'could', 'should', 'may', 'might', 'shall',
    'i', 'me', 'my', 'we', 'our', 'you', 'your', 'he', 'she', 'it',
    'they', 'them', 'their', 'this', 'that', 'these', 'those',
    'as', 'if', 'so', 'than', 'then', 'just', 'also', 'about',
}

class Preprocessor:
    def __init__(self):
        self.stop_words = _STOP_WORDS

    def clean_text(self, text):
        if not isinstance(text, str):
            text = str(text)
        # Remove URLs (broad pattern covers http, www, bare domains)
        text = re.sub(r'(https?://\S+|www\.\S+)', ' ', text)
        # Remove email addresses
        text = re.sub(r'\S+@\S+', ' ', text)
        # Remove punctuation
        text = re.sub(f'[{re.escape(string.punctuation)}]', ' ', text)
        # Remove digits
        text = re.sub(r'\d+', ' ', text)
        # Collapse whitespace
        text = re.sub(r'\s+', ' ', text)
        return text.strip()

    def remove_stopwords(self, text):
        words = text.split()
        return ' '.join(w for w in words if w not in self.stop_words)

    def normalize_text(self, text):
        return text.lower().strip()

    def process(self, text):
        cleaned = self.clean_text(text)
        normalized = self.normalize_text(cleaned)
        return self.remove_stopwords(normalized)