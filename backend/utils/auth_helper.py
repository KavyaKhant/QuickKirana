from functools import wraps
from flask import session, redirect, url_for, flash


def login_required(f):
    """Decorator: user must be logged in."""
    @wraps(f)
    def wrapper(*args, **kwargs):
        if "user_id" not in session:
            flash("Please login first.", "warning")
            return redirect(url_for("auth.login_page"))
        return f(*args, **kwargs)
    return wrapper


def role_required(role_name):
    """Decorator: user must have a specific role."""
    def decorator(f):
        @wraps(f)
        def wrapper(*args, **kwargs):
            if "user_id" not in session:
                flash("Please login first.", "warning")
                return redirect(url_for("auth.login_page"))
            if session.get("role") != role_name:
                flash("Access denied.", "danger")
                return redirect(url_for("auth.login_page"))
            return f(*args, **kwargs)
        return wrapper
    return decorator


def current_user():
    """Return basic info from session."""
    if "user_id" in session:
        return {
            "u_id": session["user_id"],
            "name": session.get("user_name"),
            "role": session.get("role"),
            "email": session.get("email")
        }
    return None