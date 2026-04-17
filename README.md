# Intelligent Spam Email Detection System

A production-quality spam detection system built with Python, Flask, Scikit-learn (Naive Bayes & TF-IDF), and a modern HTML/CSS/JavaScript frontend. It fulfills exact professional UML diagrams and design review expectations.

## Project Structure

```
spam_detector/
│── app.py
│── requirements.txt
│── README.md
│── config.py
│── Procfile
│
├── controllers/
│   └── routes.py
│
├── services/
│   ├── preprocessor.py
│   ├── feature_extractor.py
│   ├── classifier.py
│   └── report_service.py
│
├── models/
│   ├── spam_model.pkl
│   └── vectorizer.pkl
│
├── templates/
│   └── index.html
│
├── static/
│   ├── css/style.css
│   └── js/script.js
│
├── data/
│   └── spam.csv
│
└── logs/
    └── predictions.csv
```

## UML Alignment

*   **Use Case Diagram**: The frontend features "Enter Email Message," "Detect Spam," "View Result," "View Confidence Score," and "Clear Input".
*   **Class Diagram**: The backend strictly follows OOP components including `Preprocessor`, `FeatureExtractor`, `SpamClassifier`, `ReportService`, and `FlaskController` with the required methods.
*   **Sequence Diagram**: User -> Frontend UI -> Flask Route -> Preprocessor -> TF-IDF Vectorizer -> Naive Bayes Model -> Return Prediction + Confidence -> Display Result.
*   **Activity Diagram**: Built to sequentially validate input, preprocess, convert with TF-IDF, predict, show warning/success, log the prediction, and end.
*   **Component Diagram**: Strictly structured as Frontend, Backend, Business Logic, Machine Learning, Dataset, and Utilities.

## Machine Learning Requirements

This system trains a Multinomial Naive Bayes model using TF-IDF feature extraction. It also includes an evaluation script (`train_model.py`) that checks the dataset against Logistic Regression and SVM, displaying Accuracy, Precision, Recall, and F1 Score to justify Naive Bayes.

## Local Setup Instructions

1.  **Install dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

2.  **Train the model** (Ensure `data/spam.csv` exists):
    ```bash
    python train_model.py
    ```

3.  **Run the Flask Application**:
    ```bash
    python app.py
    ```

4.  **Access the App**: Navigate to `http://127.0.0.1:5000` in your browser.

## Deployment Steps

*   **Render (Web Service)**: 
    *   Connect your GitHub repository to Render.
    *   Create a new Web Service.
    *   Start Command: `gunicorn app:app`.
    *   Render will automatically detect the `requirements.txt` and `Procfile`.
*   **Netlify**: 
    *(Note: This is a Flask app, so it needs a dynamic backend. Netlify is for static sites, but you can deploy the frontend assets on Netlify and the backend on Render/Heroku if you separate them via API.)*
