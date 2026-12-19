from flask import Blueprint, render_template, request, redirect, url_for, flash
from controllers import admin_controller as ac
from models.admin_model import (
    add_category, get_all_categories, update_category, delete_category,
    add_subcategory, get_all_subcategories, update_subcategory, delete_subcategory,
    add_product, get_all_products, get_product_by_id, update_product, delete_product,
    add_offer, get_all_offers, toggle_offer, delete_offer
)
from models.delivery_person_model import assign_order
from utils.auth_helper import role_required

admin_bp = Blueprint("admin", __name__, url_prefix="/admin")


@admin_bp.route("/dashboard")
@role_required("Admin")
def dashboard():
    return render_template("admin/dashboard.html", stats=ac.get_dashboard_stats())


# ---------- CATEGORY ----------
@admin_bp.route("/categories", methods=["GET", "POST"])
@role_required("Admin")
def categories():
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        if name:
            add_category(name)
            flash("Category added.", "success")
        return redirect(url_for("admin.categories"))
    return render_template("admin/manage-category.html",
                           categories=get_all_categories(active_only=False))


@admin_bp.route("/categories/update/<int:c_id>", methods=["POST"])
@role_required("Admin")
def category_update(c_id):
    name = request.form.get("name", "")
    isactive = request.form.get("isactive") == "on"
    update_category(c_id, name, isactive)
    return redirect(url_for("admin.categories"))


@admin_bp.route("/categories/delete/<int:c_id>")
@role_required("Admin")
def category_delete(c_id):
    delete_category(c_id)
    return redirect(url_for("admin.categories"))


# ---------- SUBCATEGORY ----------
@admin_bp.route("/subcategories", methods=["GET", "POST"])
@role_required("Admin")
def subcategories():
    if request.method == "POST":
        c_id = int(request.form.get("c_id"))
        name = request.form.get("name", "").strip()
        if name:
            add_subcategory(c_id, name)
            flash("Sub-category added.", "success")
        return redirect(url_for("admin.subcategories"))
    return render_template("admin/manage-subcategory.html",
                           subcategories=get_all_subcategories(),
                           categories=get_all_categories(active_only=False))


@admin_bp.route("/subcategories/update/<int:subcate_id>", methods=["POST"])
@role_required("Admin")
def subcategory_update(subcate_id):
    name = request.form.get("name", "")
    isactive = request.form.get("isactive") == "on"
    update_subcategory(subcate_id, name, isactive)
    return redirect(url_for("admin.subcategories"))


@admin_bp.route("/subcategories/delete/<int:subcate_id>")
@role_required("Admin")
def subcategory_delete(subcate_id):
    delete_subcategory(subcate_id)
    return redirect(url_for("admin.subcategories"))


# ---------- PRODUCTS ----------
@admin_bp.route("/products", methods=["GET", "POST"])
@role_required("Admin")
def products():
    if request.method == "POST":
        subcate_id = int(request.form.get("subcate_id"))
        brand_id = request.form.get("brand_id") or None
        name = request.form.get("name", "")
        price = float(request.form.get("price", 0))
        disc = float(request.form.get("disc", 0))
        desc = request.form.get("desc", "")
        stock = int(request.form.get("stock", 0))
        final_price = round(price - (price * disc / 100.0), 2)
        add_product(subcate_id, brand_id, name, price, disc, desc, "", stock, final_price)
        flash("Product added.", "success")
        return redirect(url_for("admin.products"))
    return render_template("admin/manage-products.html",
                           products=get_all_products(active_only=False),
                           subcategories=get_all_subcategories())


@admin_bp.route("/products/update/<int:p_id>", methods=["POST"])
@role_required("Admin")
def product_update(p_id):
    name = request.form.get("name", "")
    price = float(request.form.get("price", 0))
    disc = float(request.form.get("disc", 0))
    stock = int(request.form.get("stock", 0))
    final_price = round(price - (price * disc / 100.0), 2)
    isactive = request.form.get("isactive") == "on"
    update_product(p_id, name, price, disc, stock, final_price, isactive)
    return redirect(url_for("admin.products"))


@admin_bp.route("/products/delete/<int:p_id>")
@role_required("Admin")
def product_delete(p_id):
    delete_product(p_id)
    return redirect(url_for("admin.products"))


# ---------- OFFERS ----------
@admin_bp.route("/offers", methods=["GET", "POST"])
@role_required("Admin")
def offers():
    if request.method == "POST":
        p_id = int(request.form.get("p_id"))
        title = request.form.get("title", "")
        desc = request.form.get("desc", "")
        disc_pct = float(request.form.get("disc_pct", 0))
        start_date = request.form.get("start_date")
        end_date = request.form.get("end_date")
        add_offer(p_id, title, desc, disc_pct, start_date, end_date)
        flash("Offer added.", "success")
        return redirect(url_for("admin.offers"))
    return render_template("admin/manage-offers.html",
                           offers=get_all_offers(),
                           products=get_all_products())


@admin_bp.route("/offers/toggle/<int:offer_id>")
@role_required("Admin")
def offer_toggle(offer_id):
    rows = get_all_offers()
    current = next((o for o in rows if o["Offer_id"] == offer_id), None)
    if current:
        toggle_offer(offer_id, not current["Isactive"])
    return redirect(url_for("admin.offers"))


@admin_bp.route("/offers/delete/<int:offer_id>")
@role_required("Admin")
def offer_delete(offer_id):
    delete_offer(offer_id)
    return redirect(url_for("admin.offers"))


# ---------- ORDERS ----------
@admin_bp.route("/orders")
@role_required("Admin")
def orders():
    return render_template("admin/manage-orders.html", orders=ac.list_orders())


@admin_bp.route("/orders/status/<int:o_id>", methods=["POST"])
@role_required("Admin")
def order_status(o_id):
    status = request.form.get("status")
    ac.change_order_status(o_id, status)
    return redirect(url_for("admin.orders"))


@admin_bp.route("/orders/assign", methods=["POST"])
@role_required("Admin")
def order_assign():
    o_id = int(request.form.get("o_id"))
    dp_id = int(request.form.get("dp_id"))
    assign_order(o_id, dp_id)
    flash("Order assigned to delivery person.", "success")
    return redirect(url_for("admin.orders"))


# ---------- PAYMENTS ----------
@admin_bp.route("/payments")
@role_required("Admin")
def payments():
    return render_template("admin/manage-payment.html", payments=ac.list_payments())


# ---------- FEEDBACK ----------
@admin_bp.route("/feedback")
@role_required("Admin")
def feedback():
    return render_template("admin/manage-feedback.html", feedbacks=ac.list_feedback())


@admin_bp.route("/feedback/delete/<int:fid>")
@role_required("Admin")
def feedback_delete(fid):
    ac.remove_feedback(fid)
    return redirect(url_for("admin.feedback"))


# ---------- DELIVERY STAFF ----------
@admin_bp.route("/delivery-staff")
@role_required("Admin")
def delivery_staff():
    return render_template("admin/manage-delivery-person.html",
                           staff=ac.list_delivery_persons())


@admin_bp.route("/delivery-staff/toggle/<int:dp_id>")
@role_required("Admin")
def delivery_toggle(dp_id):
    rows = ac.list_delivery_persons()
    current = next((s for s in rows if s["Dp_id"] == dp_id), None)
    if current:
        ac.toggle_staff(dp_id, not current["Is_active"])
    return redirect(url_for("admin.delivery_staff"))


# ---------- USERS ----------
@admin_bp.route("/users")
@role_required("Admin")
def users():
    return render_template("admin/manage-users.html", users=ac.list_users())


@admin_bp.route("/users/toggle/<int:u_id>")
@role_required("Admin")
def user_toggle(u_id):
    from models.user_model import get_user_by_id
    u = get_user_by_id(u_id)
    if u:
        ac.toggle_user(u_id, not u["Isactive"])
    return redirect(url_for("admin.users"))


@admin_bp.route("/users/delete/<int:u_id>")
@role_required("Admin")
def user_delete(u_id):
    ac.remove_user(u_id)
    return redirect(url_for("admin.users"))


# ---------- REPORTS ----------
@admin_bp.route("/reports")
@role_required("Admin")
def reports():
    return render_template("admin/reports.html",
                           monthly=ac.get_reports(),
                           stats=ac.get_dashboard_stats())