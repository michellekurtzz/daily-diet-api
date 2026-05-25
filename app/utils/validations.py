"""Validation utilities."""

from datetime import datetime
from app.utils.exceptions import ValidationError


def validate_meal_data(data):
    """Validate meal payload."""

    required_fields = [
        "name",
        "description",
        "date_time",
        "is_on_diet"
    ]

    if not isinstance(data, dict):
        raise ValidationError("Invalid JSON body")

    for field in required_fields:
        if field not in data:
            raise ValidationError(f"{field} is required")

    name = data.get("name")
    description = data.get("description")

    if not isinstance(name, str):
        raise ValidationError("Name must be a string")

    if not name.strip():
        raise ValidationError("Name cannot be empty")

    if not isinstance(description, str):
        raise ValidationError("Description must be a string")

    if not description.strip():
        raise ValidationError("Description cannot be empty")

    if not isinstance(data["is_on_diet"], bool):
        raise ValidationError("is_on_diet must be a boolean")

    if not isinstance(data["date_time"], str):
        raise ValidationError("date_time must be a string")

    try:
        datetime.fromisoformat(data["date_time"])
    except ValueError as exc:
        raise ValidationError("date_time must be in ISO format: YYYY-MM-DDTHH:MM:SS") from exc
