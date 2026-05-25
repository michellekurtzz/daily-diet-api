"""Custom exceptions."""


class ValidationError(Exception):
    """Raised when request validation fails."""


class MealNotFoundError(Exception):
    """Raised when meal is not found."""
