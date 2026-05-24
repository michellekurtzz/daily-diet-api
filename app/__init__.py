"""Flask application factory."""

from flask import Flask
from app.database.db import db
from app.routes.meals_routes import meals_bp


def create_app():
    """Create Flask app instance."""

    app = Flask(__name__)

    app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///database.db"
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

    db.init_app(app)

    app.register_blueprint(meals_bp)

    app.json.sort_keys = False

    @app.get("/")
    def home():
        return {"message": "Daily Diet API running"}

    return app
