from flask import request, jsonify, render_template
from services.preprocessor import Preprocessor
from services.feature_extractor import FeatureExtractor
from services.classifier import SpamClassifier
from services.report_service import ReportService
from datetime import datetime

class FlaskController:
    def __init__(self):
        self.preprocessor = Preprocessor()
        self.extractor = FeatureExtractor()
        self.classifier = SpamClassifier()
        self.reports = ReportService()

    def register_routes(self, app):
        @app.route('/')
        def home():
            return render_template('index.html')

        @app.route('/predict', methods=['POST'])
        def predict():
            try:
                data = request.get_json(silent=True)
                if not data:
                    return jsonify({'error': 'Invalid JSON body'}), 400

                text = data.get('text', '').strip()

                if not text:
                    return jsonify({'error': 'Email text is required'}), 400

                processed_text = self.preprocessor.process(text)
                features = self.extractor.transform([processed_text])

                pred = self.classifier.predict(features)[0]
                proba = self.classifier.predict_proba(features)[0]

                result_label = 'spam' if pred == 1 else 'ham'
                result_confidence = max(proba) * 100

                self.reports.log_prediction({
                    'timestamp': datetime.now().isoformat(),
                    'text': text[:100],
                    'prediction': result_label,
                    'confidence': result_confidence
                })

                return jsonify({
                    'result': result_label,
                    'confidence': round(result_confidence, 1),
                    'proba_spam': round(proba[1], 4),
                    'proba_ham': round(proba[0], 4)
                })
            except Exception as e:
                return jsonify({'error': f'Prediction failed: {str(e)}'}), 500

        @app.route('/metrics', methods=['GET'])
        def get_metrics():
            return jsonify(self.reports.get_metrics())

        @app.route('/logs', methods=['GET'])
        def get_logs():
            return jsonify(self.reports.get_logs())

        @app.route('/health', methods=['GET'])
        def health_check():
            return jsonify({"status": "healthy", "service": "Intelligent Spam Detector API"})