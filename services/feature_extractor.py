from sklearn.feature_extraction.text import TfidfVectorizer
import pickle
import os
from config import Config

class FeatureExtractor:
    def __init__(self):
        self.vectorizer = TfidfVectorizer(
            max_features=8000,
            ngram_range=(1, 2),
            min_df=1,
            sublinear_tf=True,   # log(1+tf) — reduces impact of high-freq terms
            strip_accents='unicode',
        )
        self.config = Config()

    def fit_transform(self, texts):
        return self.vectorizer.fit_transform(texts)

    def transform(self, texts):
        if not hasattr(self.vectorizer, 'vocabulary_') or not self.vectorizer.vocabulary_:
            self._load()
        return self.vectorizer.transform(texts)

    def save(self):
        os.makedirs(os.path.dirname(self.config.VECTORIZER_PATH), exist_ok=True)
        with open(self.config.VECTORIZER_PATH, 'wb') as f:
            pickle.dump(self.vectorizer, f)

    def _load(self):
        if os.path.exists(self.config.VECTORIZER_PATH):
            with open(self.config.VECTORIZER_PATH, 'rb') as f:
                self.vectorizer = pickle.load(f)
        else:
            raise FileNotFoundError(
                "Vectorizer not found. Run: python train_model.py"
            )