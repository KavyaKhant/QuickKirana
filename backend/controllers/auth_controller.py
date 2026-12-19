from flask import session
from models.user_model import (
    get_user_by_email, get_role_id, create_user
)
from werkzeug.security import check_password_hash, generate_password_hash


def authenticate(email, password):
    """
    Verify credentials.
    Returns (user_dict, role_name) on success, else (None, None).
    """
    user = get_user_by_email(email)
    if not user:
        return None, None

    # For demo, we allow plain-text passwords in DB.
    # In real use, replace with check_password_hash.
    if user["Password"] != password:
        return None, None

    if not user["Isactive"]:
        return None, None

    from models.user_model import get_role_id
    from database.db_connection import run_query
    rows = run_query(
        "SELECT Rolename FROM Role WHERE Role_id=%s",
        (user["Role_id"],), fetch=True
    )
    role_name = rows[0]["Rolename"] if rows else "Customer"
    return user, role_name


def register_user(role_name, name, email, password, contact="",
                  address="", gender="Other", pincode=""):
    role_id = get_role_id(role_name)
    if not role_id:
        return None, "Invalid role."
    existing = get_user_by_email(email)
    if existing:
        return None, "Email already registered."
    u_id = create_user(role_id, name, password, email, address,
                       gender, pincode, contact)
    if not u_id:
        return None, "Registration failed."
    return u_id, None


def set_session(user, role_name):
    session["user_id"] = user["U_id"]
    session["user_name"] = user["U_name"]
    session["email"] = user["Email_id"]
    session["role"] = role_name


def clear_session():
    session.clear()