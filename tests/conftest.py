"""Pytest configuration and global fixtures."""

# pylint: disable=redefined-outer-name

import pytest
from app import create_app
from app.database.db import db


@pytest.fixture
def app():
    """Create Flask app for tests."""

    app_instance = create_app({
        "TESTING": True,
        "SQLALCHEMY_DATABASE_URI": "sqlite:///:memory:"
    })

    with app_instance.app_context():
        db.create_all()
        yield app_instance
        db.session.remove()
        db.drop_all()


@pytest.fixture
def client(app):
    """Flask test client."""

    return app.test_client()
