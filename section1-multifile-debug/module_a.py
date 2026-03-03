"""
User management module
"""

# Removed top-level import to avoid circular dependency
# from module_b import log_analytics   ❌ Removed

# Correct import – import function instead of variable
from state import increment_count  

users = []


def add_user():
    """Add a new user"""
    
    # Properly increment global user count
    increment_count()
    
    user_id = len(users) + 1
    users.append(f"User_{user_id}")
    
    # Import inside function to prevent circular dependency
    from module_b import log_analytics
    log_analytics("user_added", user_id)
    
    return user_id


def get_user_list():
    """Get list of all users"""
    return users


def remove_user(user_id):
    """Remove a user"""
    
    if 1 <= user_id <= len(users):
        removed_user = users.pop(user_id - 1)
        
        # Import inside function (safe from circular issue)
        from module_b import log_analytics
        log_analytics("user_removed", user_id)
        
        return removed_user
    
    else:
        return None