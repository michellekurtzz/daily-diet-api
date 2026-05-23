"""Flask application factory."""

from flask import Flask

def create_app():
    """Create Flask app instance."""
    app = Flask(__name__)

    @app.get("/")
    def home():
        return {"message": "Daily Diet API running"}

    return app
