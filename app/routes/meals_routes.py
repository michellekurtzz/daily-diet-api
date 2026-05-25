"""Meals routes."""

from flask import Blueprint, jsonify, request

from app.services.meals_service import (
    create_meal,
    delete_meal,
    get_all_meals,
    get_meal_by_id,
    update_meal,
)

from app.utils.validations import validate_meal_data
from app.utils.exceptions import(
    ValidationError,
    MealNotFoundError
)

meals_bp = Blueprint("meals", __name__)


@meals_bp.route("/meals", methods=["POST"])
def create_meal_route():
    """Create a meal."""

    try:
        data = request.get_json()

        validate_meal_data(data)

        meal = create_meal(data)

        return jsonify({
            "message": "Meal created successfully",
            "meal": meal.to_dict()
        }), 201

    except ValidationError as error:
        return jsonify({
            "message": str(error)
        }), 400


@meals_bp.route("/meals", methods=["GET"])
def get_all_meals_route():
    """Return all meals."""

    meals = get_all_meals()

    return jsonify({
        "meals": meals,
        "total": len(meals)
    })


@meals_bp.route("/meals/<int:meal_id>", methods=["GET"])
def get_meal_by_id_route(meal_id):
    """Return meal by id."""

    try:
        meal = get_meal_by_id(meal_id)

        return jsonify(meal.to_dict())

    except MealNotFoundError:
        return jsonify({
            "error": "Meal not found"
        }), 404


@meals_bp.route("/meals/<int:meal_id>", methods=["PUT"])
def update_meal_route(meal_id):
    """Update a meal."""

    try:
        data = request.get_json()

        validate_meal_data(data)

        meal = update_meal(meal_id, data)

        return jsonify({
            "message": "Meal updated successfully",
            "meal": meal.to_dict()
        })

    except ValidationError as error:
        return jsonify({
            "message": str(error)
        }), 400

    except MealNotFoundError:
        return jsonify({
            "message": "Meal not found"
        }), 404


@meals_bp.route("/meals/<int:meal_id>", methods=["DELETE"])
def delete_meal_route(meal_id):
    """Delete a meal."""

    try:
        delete_meal(meal_id)

        return jsonify({
            "message": "Meal deleted successfully"
        }), 200

    except MealNotFoundError:
        return jsonify({
            "message": "Meal not found"
        }), 404
