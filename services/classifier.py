from sklearn.naive_bayes import MultinomialNB
from sklearn.linear_model import LogisticRegression
from sklearn.svm import SVC
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, confusion_matrix
from services.feature_extractor import FeatureExtractor
import pickle
import os
from config import Config

class SpamClassifier:
    def __init__(self):
        # We ensure Naive Bayes is intrinsically standard
        self.model = MultinomialNB()
        self.config = Config()
        self.feature_extractor = FeatureExtractor()

    def train_model(self, texts, y):
        """Trains Multinomial NB alongside Logistic Regression and SVM for evaluation.
        Final model permanently anchors to Multinomial NB."""
        print("\n[Beginning Dataset Feature Extraction...]")
        X = self.feature_extractor.fit_transform(texts)
        
        # Splitting logic shouldn't inherently block training, but we expect `texts` to already be prepared. 
        # For rigorous evaluation:
        from sklearn.model_selection import train_test_split
        X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

        models = {
            "Naive Bayes": MultinomialNB(alpha=0.1),  # learn priors from data
            "Logistic Regression": LogisticRegression(max_iter=1000),
            "SVM": SVC(kernel='linear', probability=True)
        }

        best_acc = 0
        best_name = ""

        print("\n[Evaluating ML Algorithms:]")
        for name, m in models.items():
            m.fit(X_train, y_train)
            pred = m.predict(X_test)
            
            acc = accuracy_score(y_test, pred)
            prec = precision_score(y_test, pred, zero_division=0)
            rec = recall_score(y_test, pred, zero_division=0)
            f1 = f1_score(y_test, pred, zero_division=0)
            
            print(f"-- {name} -- ")
            print(f"Accuracy: {acc:.4f} | Precision: {prec:.4f} | Recall: {rec:.4f} | F1: {f1:.4f}")
            
            if acc > best_acc:
                best_acc = acc
                best_name = name

        print(f"\n[Best Evaluated Architecture: {best_name}]")
        print("\n[Applying architectural instruction overriding... Deploying Naive Bayes]")
        
        # Fix production model precisely over all data
        self.model = models["Naive Bayes"]
        self.model.fit(X, y)
        self.save_model()
        self.feature_extractor.save()

    def predict(self, feature_matrix):
        """Yields binary classification on given extracted feature matrix."""
        if not hasattr(self.model, 'classes_'):
            self.load_model()
        return self.model.predict(feature_matrix)

    def predict_proba(self, feature_matrix):
        """Yields probabilistic classes for feature matrices."""
        if not hasattr(self.model, 'classes_'):
            self.load_model()
        return self.model.predict_proba(feature_matrix)

    def save_model(self):
        """Persists trained system natively."""
        os.makedirs(os.path.dirname(self.config.SPAM_MODEL_PATH), exist_ok=True)
        with open(self.config.SPAM_MODEL_PATH, 'wb') as f:
            pickle.dump(self.model, f)
            print(f"[Saved classification pipeline successfully to {self.config.SPAM_MODEL_PATH}]")

    def load_model(self):
        if os.path.exists(self.config.SPAM_MODEL_PATH):
            with open(self.config.SPAM_MODEL_PATH, 'rb') as f:
                self.model = pickle.load(f)
        else:
            raise FileNotFoundError(
                "Model not found. Run: python train_model.py"
            )