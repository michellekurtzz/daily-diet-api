"""Flask application factory."""

from flask import Flask
from app.database.db import db


def create_app():
    """Create Flask app instance."""

    app = Flask(__name__)

    app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///database.db"
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

    db.init_app(app)

    @app.get("/")
    def home():
        return {"message": "Daily Diet API running"}

    return app
