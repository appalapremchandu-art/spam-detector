import pandas as pd
import os
from services.classifier import SpamClassifier
from services.preprocessor import Preprocessor
from config import Config

def load_dataset_structured(config):
    """Bridges directory dataset logic gracefully matching specifications."""
    texts = []
    labels = []
    
    spam_dir = os.path.join(config.DATA_DIR, 'spam')
    ham_dir = os.path.join(config.DATA_DIR, 'ham')
    
    # 1. Look for strictly requested structural folders
    if os.path.exists(spam_dir) or os.path.exists(ham_dir):
        print(f"[Activating primary folder structural dataloader targeting -> {config.DATA_DIR}/spam & /ham]")
        if os.path.exists(spam_dir):
            for fname in os.listdir(spam_dir):
                if fname.endswith('.txt'):
                    with open(os.path.join(spam_dir, fname), 'r', encoding='utf-8', errors='ignore') as f:
                        texts.append(f.read())
                        labels.append('spam')
                        
        if os.path.exists(ham_dir):
            for fname in os.listdir(ham_dir):
                if fname.endswith('.txt'):
                    with open(os.path.join(ham_dir, fname), 'r', encoding='utf-8', errors='ignore') as f:
                        texts.append(f.read())
                        labels.append('ham')
                        
    # 2. Implement explicitly requested fallback targeting CSV payload 
    elif os.path.exists(config.SPAM_DATA_PATH):
         print(f"[Activating fallback mechanism. Loading from -> {config.SPAM_DATA_PATH}]")
         df = pd.read_csv(config.SPAM_DATA_PATH, encoding='latin-1')
         # Support both common column naming conventions
         if 'text' in df.columns and 'label' in df.columns:
             texts = df['text'].tolist()
             labels = df['label'].tolist()
         elif 'v1' in df.columns and 'v2' in df.columns:
             # UCI SMS spam dataset format
             texts = df['v2'].tolist()
             labels = df['v1'].tolist()
         else:
             # Last resort: assume first col = label, second col = text
             texts = df.iloc[:, 1].tolist()
             labels = df.iloc[:, 0].tolist()
         
    return texts, labels

def main():
    print("[Initiating production machine learning build lifecycle...]")
    config = Config()
    
    texts, labels = load_dataset_structured(config)
    if not texts:
        print("[CRITICAL: No raw payloads discovered. Terminating execution workflow.]")
        return
        
    print(f"[Detected {len(texts)} data points. Activating Neural Preprocessor...]")
    
    # ML Requirement: Pipeline execution bridging preprocessor exclusively
    preprocessor = Preprocessor()
    processed_texts = []
    
    for idx, t in enumerate(texts):
        if idx % 1000 == 0 and idx > 0:
            print(f"   -> preprocessed {idx} entries...")
        processed_texts.append(preprocessor.process(t))
        
    y = [1 if lbl == 'spam' else 0 for lbl in labels]
    
    classifier = SpamClassifier()
    # Pushes strictly mapped datasets into encapsulated ML comparative training logic
    classifier.train_model(processed_texts, y)

if __name__ == "__main__":
    main()