from flask import Blueprint, render_template, request, redirect, url_for, session, flash
from controllers import delivery_controller as dc
from utils.auth_helper import role_required

delivery_bp = Blueprint("delivery", __name__, url_prefix="/delivery")


@delivery_bp.route("/dashboard")
@role_required("Delivery")
def dashboard():
    orders = dc.assigned_orders(session.get("user_id"))
    pending = [o for o in orders if o["Assign_status"] != "Delivered"]
    return render_template("delivery/dashboard.html",
                           pending=pending,
                           total_pending=len(pending),
                           user_name=session.get("user_name"))


@delivery_bp.route("/assigned-orders")
@role_required("Delivery")
def assigned_orders():
    orders = dc.assigned_orders(session.get("user_id"))
    return render_template("delivery/assigned-orders.html", orders=orders)


@delivery_bp.route("/update-status/<int:assign_id>", methods=["POST"])
@role_required("Delivery")
def update_status(assign_id):
    new_status = request.form.get("status", "Delivered")
    dc.update_status(assign_id, new_status)
    flash("Status updated.", "success")
    return redirect(url_for("delivery.assigned_orders"))


@delivery_bp.route("/history")
@role_required("Delivery")
def history():
    return render_template("delivery/history.html",
                           history=dc.history(session.get("user_id")))


@delivery_bp.route("/profile")
@role_required("Delivery")
def profile():
    from models.delivery_person_model import get_delivery_person_by_user
    dp = get_delivery_person_by_user(session.get("user_id"))
    return render_template("delivery/profile.html", dp=dp)


@delivery_bp.route("/cod/<int:assign_id>")
@role_required("Delivery")
def cod_page(assign_id):
    return render_template("delivery/cod-payment.html", assign_id=assign_id)