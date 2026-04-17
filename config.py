import os

class Config:
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))

    SECRET_KEY = os.environ.get('SECRET_KEY', 'default_secret_key_for_dev')

    MODEL_DIR = os.path.join(BASE_DIR, 'models')
    DATA_DIR = os.path.join(BASE_DIR, 'data')
    LOGS_DIR = os.path.join(BASE_DIR, 'logs')

    SPAM_MODEL_PATH = os.path.join(MODEL_DIR, 'spam_model.pkl')
    VECTORIZER_PATH = os.path.join(MODEL_DIR, 'vectorizer.pkl')
    SPAM_DATA_PATH = os.path.join(DATA_DIR, 'spam.csv')

    PREDICTIONS_LOG_PATH = os.path.join(LOGS_DIR, 'predictions.csv')
    LOGS_PATH = os.path.join(LOGS_DIR, 'app.log')