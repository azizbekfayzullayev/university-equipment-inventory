from db.db import execute_query
from flask import jsonify


def get_userInfo():
    """
    Derives a demo current user from the users table (first row).
    Returns a dict with fields used in templates:
    - firstname
    - surname
    - employee_id_number (mapped from hemis_id)
    - picture (placeholder avatar URL)
    """
    query = "SELECT * FROM users LIMIT 1"

    try:
        users = execute_query(query)
        if not users or len(users) == 0:
            # Return a default demo user if no users exist
            return {
                "firstname": "Demo",
                "surname": "User",
                "employee_id_number": 0,
                "picture": "/static/images/logo/buxdu_logo.png",
            }

        # Get first user row: id, hemis_id, name
        user = users[0]
        hemis_id = user[1] if len(user) > 1 else 0
        user_name = user[2] if len(user) > 2 else "Demo User"

        # Split name into firstname and surname (simple split on space)
        name_parts = user_name.split(" ", 1)
        firstname = name_parts[0] if name_parts else "Demo"
        surname = name_parts[1] if len(name_parts) > 1 else "User"

        return {
            "firstname": firstname,
            "surname": surname,
            "employee_id_number": hemis_id,
            "picture": "/static/images/logo/buxdu_logo.png",
        }
    except Exception:
        # Return a default demo user on error
        return {
            "firstname": "Demo",
            "surname": "User",
            "employee_id_number": 0,
            "picture": "/static/images/logo/buxdu_logo.png",
        }


def get_users():
    query = """
        SELECT * from users
    """

    try:
        users = execute_query(query)
    except Exception as e:
        return jsonify({"message" : e}), 404
    
    hemis_ids = []
    users_data = []
    for user in users:
        users_data.append({
                "id": user[0],
                "hemis_id": user[1],
                "name": user[2]})
        hemis_ids.append(user[1])

    return users_data, hemis_ids