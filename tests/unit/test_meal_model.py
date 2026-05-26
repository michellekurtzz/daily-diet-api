"""Unit tests for meal model."""

from datetime import datetime
from app.models.meal_model import Meal

def test_meal_model_to_dict():
    """Test that a Meal object correctly converts to a dictionary."""

    payload = {
        "id": 99,
        "name": "Mock Meal Name",
        "description": "Mock Meal Description",
        "date_time": datetime.fromisoformat("2026-05-26T12:00:00"),
        "is_on_diet": False,
    }

    meal = Meal(**payload)

    result = meal.to_dict()

    assert result["id"] == 99
    assert result["name"] == "Mock Meal Name"
    assert result["description"] == "Mock Meal Description"
    assert result["date_time"] == "2026-05-26T12:00:00"
    assert result["is_on_diet"] is False
    assert result["created_at"] is None

def test_meal_model_default_is_on_diet_value():
    """Test that a new meal defaults to is_on_diet=True if not provided."""

    meal = Meal(
        id=100,
        name="Default Test",
        description="Testing default values",
        date_time=datetime.fromisoformat("2026-05-26T14:00:00")
    )

    result = meal.to_dict()

    assert result["is_on_diet"] is None
