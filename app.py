from flask import Flask
from config import Config
from controllers.routes import FlaskController

app = Flask(__name__)
app.config.from_object(Config)

try:
    controller = FlaskController()
    controller.register_routes(app)
except Exception as e:
    print(f"[Startup warning] Service init error: {e}")
    # Register routes with a degraded controller so the page still loads
    from flask import render_template
    @app.route('/')
    def home():
        return render_template('index.html')

if __name__ == '__main__':
    app.run(debug=True)