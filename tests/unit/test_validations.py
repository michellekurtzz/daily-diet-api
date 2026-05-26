"""Unit tests for meal validations."""

import pytest
from app.utils.exceptions import ValidationError
from app.utils.validations import validate_meal_data


def test_validate_meal_data_with_valid_payload():
    """Test validation with a 100% valid payload."""

    payload = {
        "name": "Valid name",
        "description": "Valid description",
        "date_time": "2026-05-26T12:00:00",
        "is_on_diet": True
    }

    validate_meal_data(payload)


@pytest.mark.parametrize(
    "invalid_payload, expected_error",
    [
        (None, "Invalid JSON body"),
        ({}, "name is required"),

        (
            {"description": "Valid description",
             "date_time":"2026-05-26T12:00:00",
             "is_on_diet":True}, "name is required"
        ),

        (
            {"name": 123,
             "description": "Valid description",
             "date_time": "2026-05-26T12:00:00",
             "is_on_diet": True}, "Name must be a string"
        ),

        (
            {"name": "",
             "description": "Valid description",
             "date_time": "2026-05-26T12:00:00",
             "is_on_diet": True
            }, "Name cannot be empty"
        ),

        (
            {"name": "   ",
             "description": "Valid description",
             "date_time": "2026-05-26T12:00:00",
             "is_on_diet": True
            }, "Name cannot be empty"
        ),

        (
            { "name": "Valid name",
             "date_time": "2026-05-26T12:00:00",
             "is_on_diet": True
            }, "description is required"
        ),

        (
            {"name": "Valid name",
             "description": 123,
             "date_time": "2026-05-26T12:00:00",
             "is_on_diet": True
            }, "Description must be a string"
        ),

        (
            {"name": "Valid name",
             "description": "",
             "date_time": "2026-05-26T12:00:00",
             "is_on_diet": True
            }, "Description cannot be empty"
        ),

        (
            {"name": "Valid name",
             "description": "   ",
             "date_time": "2026-05-26T12:00:00",
             "is_on_diet": True
            }, "Description cannot be empty"
        ),

        (
            {"name": "Valid name",
             "description": "Valid description",
             "is_on_diet": True
            }, "date_time is required"
        ),

        (
            {"name": "Valid name",
             "description": "Valid description",
             "date_time": 123,
             "is_on_diet": True
            }, "date_time must be a string"
        ),

        (
            {"name": "Valid name",
             "description": "Valid description",
             "date_time": "invalid-date",
             "is_on_diet": True
            }, "date_time must be in ISO format: YYYY-MM-DDTHH:MM:SS"
        ),

        (
            {"name": "Valid name",
             "description": "Valid description",
             "date_time": "2026-05-26T12:00:00"
            }, "is_on_diet is required"
        ),

        (
            {"name": "Valid name",
             "description": "Valid description",
             "date_time": "2026-05-26T12:00:00",
             "is_on_diet": "yes"
            }, "is_on_diet must be a boolean"
        ),
    ]
)
def test_validate_meal_data_errors(invalid_payload, expected_error):
    """Test all possible validation error scenarios."""

    with pytest.raises(ValidationError) as exc:
        validate_meal_data(invalid_payload)

    assert str(exc.value) == expected_error
