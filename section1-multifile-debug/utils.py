"""
Utility functions
"""

from config import MAX_USERS


def calculate_capacity(current, maximum):
    """
    Check if system has capacity for more users.
    Returns True if there is still room.
    """
    # Correct logic: system has room when current < maximum
    return current < maximum


def validate_user_id(user_id):
    """Validate user ID is positive"""
    return isinstance(user_id, int) and user_id > 0


def get_max_capacity():
    """Return maximum capacity"""
    return MAX_USERS


def hidden_bonus_calculator(x):
    """
    Safe bonus calculator.
    Previously caused division by zero error.
    """
    if x == 0:
        return 0  # Prevent crash
    return x / 1  # Safe placeholder logic


def efficient_function(data):
    """
    Optimized version of inefficient_function.
    Simply returns a copy of the list.
    """
    return list(data)