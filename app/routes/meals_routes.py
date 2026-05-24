"""Meals routes."""

from flask import Blueprint, jsonify, request

from app.services.meals_service import (
    create_meal,
    delete_meal,
    get_all_meals,
    get_meal_by_id,
    update_meal,
)

meals_bp = Blueprint("meals", __name__)


@meals_bp.route("/meals", methods=["POST"])
def create_meal_route():
    """Create a meal."""

    data = request.get_json()

    meal = create_meal(data)

    return jsonify(meal.to_dict()), 201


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

    meal = get_meal_by_id(meal_id)

    if not meal:
        return jsonify({"error": "Meal not found"}), 404

    return jsonify(meal.to_dict())


@meals_bp.route("/meals/<int:meal_id>", methods=["PUT"])
def update_meal_route(meal_id):
    """Update a meal."""

    data = request.get_json()

    meal = update_meal(meal_id, data)

    if not meal:
        return jsonify({"error": "Meal not found"}), 404

    return jsonify({
        "message": "Meal updated successfully",
        "meal": meal.to_dict()
    })


@meals_bp.route("/meals/<int:meal_id>", methods=["DELETE"])
def delete_meal_route(meal_id):
    """Delete a meal."""

    deleted = delete_meal(meal_id)

    if not deleted:
        return jsonify({"error": "Meal not found"}), 404

    return jsonify({
        "message": "Meal deleted successfully"
    }), 200
