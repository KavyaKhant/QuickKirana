from flask import Blueprint, render_template, request, redirect, url_for, session, flash
from controllers import customer_controller as cc
from utils.auth_helper import role_required

customer_bp = Blueprint("customer", __name__, url_prefix="/customer")


def uid():
    return session.get("user_id")


# ---------- DASHBOARD ----------
@customer_bp.route("/dashboard")
@role_required("Customer")
def dashboard():
    reminders = cc.reminders(uid())
    budget = cc.budget_info(uid())
    return render_template("customer/dashboard.html",
                           reminders=reminders, budget=budget,
                           user_name=session.get("user_name"))


# ---------- CATEGORIES ----------
@customer_bp.route("/categories")
@role_required("Customer")
def categories():
    return render_template("customer/categories.html",
                           categories=cc.list_categories(),
                           products=cc.list_products())


@customer_bp.route("/subcategory/<int:c_id>")
@role_required("Customer")
def subcategory(c_id):
    subs = cc.list_subcategories(c_id)
    return render_template("customer/subcategories.html", subcategories=subs, c_id=c_id)


# ---------- PRODUCTS ----------
@customer_bp.route("/products")
@role_required("Customer")
def products():
    q = request.args.get("q", "")
    return render_template("customer/products_list.html",
                           products=cc.search(q), q=q)


@customer_bp.route("/product/<int:p_id>")
@role_required("Customer")
def product_detail(p_id):
    return render_template("customer/product-details.html",
                           product=cc.product_detail(p_id))


# ---------- CART ----------
@customer_bp.route("/cart")
@role_required("Customer")
def cart():
    cart_id, items, total = cc.get_cart_items(uid())
    return render_template("customer/cart.html",
                           items=items, total=total, cart_id=cart_id)


@customer_bp.route("/cart/add/<int:p_id>", methods=["POST"])
@role_required("Customer")
def cart_add(p_id):
    qty = int(request.form.get("qty", 1))
    cc.add_to_cart(uid(), p_id, qty)
    return redirect(url_for("customer.cart"))


@customer_bp.route("/cart/remove/<int:item_id>")
@role_required("Customer")
def cart_remove(item_id):
    cc.remove_from_cart(item_id)
    return redirect(url_for("customer.cart"))


# ---------- MONTHLY LIST ----------
@customer_bp.route("/monthly-list")
@role_required("Customer")
def monthly_list():
    list_obj, items, total = cc.get_monthly(uid())
    budget = cc.budget_info(uid())
    return render_template("customer/monthly-list.html",
                           list_obj=list_obj, items=items,
                           total=total, budget=budget)


@customer_bp.route("/monthly-list/add", methods=["POST"])
@role_required("Customer")
def monthly_add():
    p_id = int(request.form.get("p_id"))
    qty = int(request.form.get("qty", 1))
    cc.add_monthly_item(uid(), p_id, qty)
    return redirect(url_for("customer.monthly_list"))


@customer_bp.route("/monthly-list/update/<int:item_id>", methods=["POST"])
@role_required("Customer")
def monthly_update(item_id):
    qty = int(request.form.get("qty", 1))
    cc.update_monthly_qty(item_id, qty)
    return redirect(url_for("customer.monthly_list"))


@customer_bp.route("/monthly-list/remove/<int:item_id>")
@role_required("Customer")
def monthly_remove(item_id):
    cc.delete_monthly_item(item_id)
    return redirect(url_for("customer.monthly_list"))


@customer_bp.route("/monthly-list/reorder")
@role_required("Customer")
def monthly_reorder():
    ok, msg = cc.reorder_monthly(uid())
    flash(msg, "success" if ok else "danger")
    return redirect(url_for("customer.cart"))


# ---------- CHECKOUT & ORDER ----------
@customer_bp.route("/checkout", methods=["GET", "POST"])
@role_required("Customer")
def checkout():
    if request.method == "POST":
        address = request.form.get("address", "").strip()
        pay_mode = request.form.get("pay_mode", "COD")
        o_id, err = cc.place_order(uid(), address, pay_mode)
        if err:
            flash(err, "danger")
            return redirect(url_for("customer.cart"))
        flash("Order placed successfully!", "success")
        return redirect(url_for("customer.order_confirm", o_id=o_id))

    _, items, total = cc.get_cart_items(uid())
    return render_template("customer/checkout.html", items=items, total=total)


@customer_bp.route("/order-confirm/<int:o_id>")
@role_required("Customer")
def order_confirm(o_id):
    order, items, payment = cc.order_details(o_id)
    return render_template("customer/order-confirmation.html",
                           order=order, items=items, payment=payment)


@customer_bp.route("/orders")
@role_required("Customer")
def orders():
    return render_template("customer/orders.html", orders=cc.my_orders(uid()))


@customer_bp.route("/track/<int:o_id>")
@role_required("Customer")
def track(o_id):
    order, items, payment = cc.order_details(o_id)
    return render_template("customer/track-order.html",
                           order=order, items=items, payment=payment)


@customer_bp.route("/order/cancel/<int:o_id>")
@role_required("Customer")
def order_cancel(o_id):
    cc.cancel_my_order(o_id)
    flash("Order cancelled.", "info")
    return redirect(url_for("customer.orders"))


# ---------- FEEDBACK ----------
@customer_bp.route("/feedback", methods=["GET", "POST"])
@role_required("Customer")
def feedback():
    if request.method == "POST":
        p_id = int(request.form.get("p_id"))
        rating = int(request.form.get("rating"))
        comment = request.form.get("comment", "")
        cc.submit_feedback(p_id, uid(), rating, comment)
        flash("Thanks for your feedback!", "success")
        return redirect(url_for("customer.feedback"))
    return render_template("customer/feedback.html",
                           feedbacks=cc.my_feedback(uid()))


# ---------- PROFILE ----------
@customer_bp.route("/profile", methods=["GET", "POST"])
@role_required("Customer")
def profile():
    from models.user_model import get_user_by_id, update_user_profile
    if request.method == "POST":
        name = request.form.get("name", "")
        address = request.form.get("address", "")
        pincode = request.form.get("pincode", "")
        contact = request.form.get("contact", "")
        update_user_profile(uid(), name, address, pincode, contact)
        flash("Profile updated.", "success")
        return redirect(url_for("customer.profile"))
    user = get_user_by_id(uid())
    return render_template("customer/profile.html", user=user)