"""Meals services."""

from app.database.db import db
from app.models.meal_model import Meal
from datetime import datetime
from app.utils.exceptions import MealNotFoundError


def create_meal(data):
    """Create a new meal."""

    meal = Meal(
        name=data["name"],
        description=data["description"],
        date_time=datetime.fromisoformat(data["date_time"]),
        is_on_diet=data["is_on_diet"],
    )

    db.session.add(meal)
    db.session.commit()

    return meal


def get_all_meals():
    """Return all meals."""

    meals = Meal.query.all()

    return [meal.to_dict() for meal in meals]


def get_meal_by_id(meal_id):
    """Return meal by id."""

    meal = db.session.get(Meal, meal_id)

    if not meal:
        raise MealNotFoundError

    return meal


def update_meal(meal_id, data):
    """Update meal by id."""

    meal = get_meal_by_id(meal_id)

    meal.name = data["name"]
    meal.description = data["description"]
    meal.date_time = datetime.fromisoformat(data["date_time"])
    meal.is_on_diet = data["is_on_diet"]

    db.session.commit()

    return meal


def delete_meal(meal_id):
    """Delete meal by id."""

    meal = get_meal_by_id(meal_id)

    db.session.delete(meal)
    db.session.commit()

    return True
