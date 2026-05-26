"""Unit tests for meal service."""

import pytest
from app.database.db import db
from app.models.meal_model import Meal
from app.utils.exceptions import MealNotFoundError
from app.services.meals_service import (
    create_meal,
    get_all_meals,
    get_meal_by_id,
    update_meal,
    delete_meal
)

def create_mock_meals():
    """Helper function to populate the database and return the created objects."""

    payload_one = {
        "name": "Name 1",
        "description": "Desc 1",
        "date_time": "2026-05-26T12:00:00",
        "is_on_diet": True
    }
    payload_two = {
        "name": "Name 2",
        "description": "Desc 2",
        "date_time": "2026-05-26T12:00:00",
        "is_on_diet": True
    }
    payload_three = {
        "name": "Name 3",
        "description": "Desc 3",
        "date_time": "2026-05-26T12:00:00",
        "is_on_diet": False
    }

    t1 = create_meal(payload_one)
    t2 = create_meal(payload_two)
    t3 = create_meal(payload_three)

    return [t1, t2, t3]


def test_create_meal_saves_to_database(app):
    """Test that create_meal correctly instantiates and saves a meal."""

    with app.app_context():
        payload = {
            "name": "Valid Name", 
             "description": "Valid Desc", 
             "date_time": "2026-05-26T12:00:00", 
             "is_on_diet": True
        }

        created_meal = create_meal(payload)

        assert created_meal.id is not None
        assert created_meal.name== payload["name"]
        assert created_meal.description == payload["description"]
        assert created_meal.date_time.isoformat() == payload["date_time"]
        assert created_meal.is_on_diet is True

        meal_in_db = db.session.get(Meal, created_meal.id)
        assert meal_in_db is not None
        assert meal_in_db.name == payload["name"]


def test_get_all_meals_returns(app):
    """Test that listing all meals returns all saved records in the database."""

    with app.app_context():
        create_mock_meals()

        meals_dict_list = get_all_meals()

        assert len(meals_dict_list) == 3

        assert meals_dict_list[0]["name"] == "Name 1"
        assert meals_dict_list[1]["name"] == "Name 2"
        assert meals_dict_list[2]["name"] == "Name 3"


def test_get_meal_by_id(app):
    """Test return meal by id."""

    with app.app_context():
        created_list = create_mock_meals()

        target_id = created_list[1].id

        meal = get_meal_by_id(target_id)

        assert meal is not None
        assert meal.id == target_id
        assert meal.name == "Name 2"


def test_get_meal_by_id_error(app):
    """Test that searching for a non-existent ID handles correctly."""

    with app.app_context():
        create_mock_meals()

        with pytest.raises(MealNotFoundError):
            get_meal_by_id(9999)


def test_update_meal(app):
    """Test update meal by id using the service function."""

    with app.app_context():
        created_list = create_mock_meals()

        target_id = created_list[2].id

        payload = {
            "name": "Name 3 Update",
            "description": "Desc 3 Update",
            "date_time": "2026-05-26T12:00:00",
            "is_on_diet": True
        }

        updated_meal= update_meal(target_id, payload)

        assert updated_meal is not None
        assert updated_meal.id == target_id
        assert updated_meal.name == "Name 3 Update"
        assert updated_meal.is_on_diet is True

        meal_in_db = get_meal_by_id(target_id)
        assert meal_in_db.name == "Name 3 Update"


def test_delete_meal(app):
    """Test delete meal by id using the service function."""

    with app.app_context():
        created_list = create_mock_meals()

        target_id = created_list[1].id

        delete_meal(target_id)

        with pytest.raises(MealNotFoundError):
            get_meal_by_id(target_id)
