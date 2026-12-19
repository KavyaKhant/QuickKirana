from flask import Blueprint, render_template, request, redirect, url_for, session, flash
from controllers.auth_controller import (
    authenticate, register_user, set_session, clear_session
)
from controllers.delivery_controller import get_dp_id
from models.delivery_person_model import add_delivery_person
from database.db_connection import run_query

auth_bp = Blueprint("auth", __name__)


@auth_bp.route("/")
def index():
    return render_template("index.html")


@auth_bp.route("/login", methods=["GET", "POST"])
def login_page():
    if request.method == "POST":
        email = request.form.get("email", "").strip()
        password = request.form.get("password", "").strip()
        user, role = authenticate(email, password)
        if not user:
            flash("Invalid email or password.", "danger")
            return redirect(url_for("auth.login_page"))

        set_session(user, role)

        # Delivery person needs their Dp_id in session
        if role == "Delivery":
            dp_id = get_dp_id(user["U_id"])
            session["dp_id"] = dp_id

        if role == "Admin":
            return redirect(url_for("admin.dashboard"))
        elif role == "Delivery":
            return redirect(url_for("delivery.dashboard"))
        else:
            return redirect(url_for("customer.dashboard"))

    return render_template("login.html")


@auth_bp.route("/register", methods=["GET", "POST"])
def register_page():
    if request.method == "POST":
        role_name = request.form.get("role", "Customer")
        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip()
        password = request.form.get("password", "").strip()
        contact = request.form.get("contact", "").strip()

        u_id, err = register_user(role_name, name, email, password, contact)
        if err:
            flash(err, "danger")
            return redirect(url_for("auth.register_page"))

        # If delivery person, also insert into Delivery_Person
        if role_name == "Delivery":
            add_delivery_person(u_id, name, "", email, password, contact, "")

        flash("Registration successful. Please login.", "success")
        return redirect(url_for("auth.login_page"))

    return render_template("register.html")


@auth_bp.route("/logout")
def logout():
    clear_session()
    return redirect(url_for("auth.index"))