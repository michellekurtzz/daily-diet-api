"""Integration tests for meal routes."""

import requests
import pytest

BASE_URL = "http://127.0.0.1:5000"
TIMEOUT = 5
NOT_FOUND_MEAL_ID = 999999

def create_meal_payload():
    """Return valid meal payload."""

    return {
        "name": "Test Meal",
        "description": "Meal description",
        "date_time": "2026-05-24T12:30:00",
        "is_on_diet": False
    }


def create_meal_request(payload=None):
    """Create meal and return response."""

    if payload is None:
        payload = create_meal_payload()

    return requests.post(
        f"{BASE_URL}/meals",
        json=payload,
        timeout=TIMEOUT
    )


@pytest.fixture
def created_meal():
    """Create temporary meal for integration tests."""

    response = create_meal_request()

    assert response.status_code == 201

    meal_data = response.json()["meal"]

    try:
        yield meal_data

    finally:
        requests.delete(
            f"{BASE_URL}/meals/{meal_data['id']}",
            timeout=TIMEOUT
        )


def test_create_meal():
    """Test create meal route."""

    payload = {
        "name": "Pizza",
        "description": "Cheat meal",
        "date_time": "2026-05-24T20:00:00",
        "is_on_diet": False
    }

    response = create_meal_request(payload)

    assert response.status_code == 201

    data = response.json()

    assert "message" in data
    assert "meal" in data

    meal = data["meal"]

    assert meal["id"] is not None
    assert meal["name"] == payload["name"]
    assert meal["description"] == payload["description"]
    assert meal["is_on_diet"] is False

    requests.delete(
        f"{BASE_URL}/meals/{meal['id']}",
        timeout=TIMEOUT
    )


def test_create_meal_without_name():
    """Test create meal without required name."""

    payload = {
        "description": "Missing name",
        "date_time": "2026-05-24T12:00:00",
        "is_on_diet": False
    }

    response = create_meal_request(payload)

    assert response.status_code == 400

    data = response.json()

    assert "message" in data


def test_get_all_meals():
    """Test get all meals route."""

    response = requests.get(
        f"{BASE_URL}/meals",
        timeout=TIMEOUT
    )

    assert response.status_code == 200

    data = response.json()

    assert "meals" in data
    assert "total" in data

    assert isinstance(data["meals"], list)
    assert isinstance(data["total"], int)


def test_get_meal_by_id(created_meal):
    """Test get meal by id route."""
    # pylint: disable=redefined-outer-name

    meal_id = created_meal["id"]

    response = requests.get(
        f"{BASE_URL}/meals/{meal_id}",
        timeout=TIMEOUT
    )

    assert response.status_code == 200

    data = response.json()

    assert data["id"] == meal_id
    assert data["name"] == created_meal["name"]
    assert data["description"] == created_meal["description"]
    assert data["is_on_diet"] is False


def test_get_meal_not_found():
    """Test get non-existent meal."""

    response = requests.get(
        f"{BASE_URL}/meals/{NOT_FOUND_MEAL_ID}",
        timeout=TIMEOUT
    )

    assert response.status_code == 404

    data = response.json()

    assert "error" in data
    assert data["error"] == "Meal not found"


def test_update_meal(created_meal):
    """Test update meal route using a fixture."""
    # pylint: disable=redefined-outer-name

    meal_id = created_meal["id"]

    payload = {
        "name": "Updated name",
        "description": "Updated description",
        "date_time": "2026-05-25T18:00:00",
        "is_on_diet": True
        }

    response = requests.put(
        f"{BASE_URL}/meals/{meal_id}",
        json=payload,
        timeout=TIMEOUT
    )

    assert response.status_code == 200

    data = response.json()

    updated_meal = data["meal"]

    assert updated_meal["name"] == payload["name"]
    assert updated_meal["description"] == payload["description"]
    assert updated_meal["is_on_diet"] is True

    # Validate persistence in database
    get_response = requests.get(
        f"{BASE_URL}/meals/{meal_id}",
        timeout=TIMEOUT
    )

    persisted_meal = get_response.json()

    assert persisted_meal["name"] == payload["name"]
    assert persisted_meal["description"] == payload["description"]
    assert persisted_meal["is_on_diet"] is True

def test_delete_meal():
    """Test delete meal route."""

    create_response = create_meal_request()
    meal_id = create_response.json()["meal"]["id"]

    response = requests.delete(
        f"{BASE_URL}/meals/{meal_id}",
        timeout=TIMEOUT
    )

    assert response.status_code in [200, 204]

    data = response.json()

    assert data["message"] == "Meal deleted successfully"

    get_response = requests.get(
        f"{BASE_URL}/meals/{meal_id}",
        timeout=TIMEOUT
    )

    assert get_response.status_code == 404
