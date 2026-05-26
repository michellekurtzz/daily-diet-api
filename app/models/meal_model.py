"""Meal model."""

from datetime import datetime, timezone
from app.database.db import db

# pylint: disable=too-few-public-methods

class Meal(db.Model):
    """Represents a meal."""

    __tablename__ = "meals"

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    name = db.Column(
        db.String(255),
        nullable=False
    )

    description = db.Column(
        db.String(500),
        nullable=False
    )

    date_time = db.Column(
        db.DateTime,
        nullable=False
    )

    is_on_diet = db.Column(
        db.Boolean,
        nullable=False,
        default=True
    )

    created_at = db.Column(
        db.DateTime,
        nullable=False,
        default=lambda: datetime.now(timezone.utc)
    )


    def to_dict(self):
        """Convert meal object to dictionary."""

        return {
            "id": self.id,
            "name": self.name,
            "description": self.description,
            "date_time": (self.date_time.isoformat() if self.date_time else None),
            "is_on_diet": self.is_on_diet,
            "created_at": (self.created_at.isoformat() if self.created_at else None),
        }
