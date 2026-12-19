from flask import Blueprint, render_template, request
from models.admin_model import (
    get_all_categories, get_subcategories_by_category,
    get_all_products, get_product_by_id, search_products, get_all_offers
)
from models.feedback_model import get_feedback_by_product

visitor_bp = Blueprint("visitor", __name__)


@visitor_bp.route("/products")
def products():
    q = request.args.get("q", "").strip()
    if q:
        items = search_products(q)
    else:
        items = get_all_products(active_only=True)
    cats = get_all_categories(active_only=True)
    return render_template("products.html", products=items, categories=cats, q=q)


@visitor_bp.route("/category/<int:c_id>")
def category_products(c_id):
    subs = get_subcategories_by_category(c_id)
    products = []
    for s in subs:
        rows = __import__("database.db_connection", fromlist=["run_query"]).run_query(
            "SELECT * FROM Product WHERE Subcate_id=%s AND IsActive=TRUE",
            (s["Subcate_id"],), fetch=True
        )
        if rows:
            products.extend(rows)
    return render_template("products.html", products=products, categories=get_all_categories())


@visitor_bp.route("/product/<int:p_id>")
def product_detail(p_id):
    p = get_product_by_id(p_id)
    fb = get_feedback_by_product(p_id)
    return render_template("product-details.html", product=p, feedbacks=fb)


@visitor_bp.route("/offers")
def offers():
    return render_template("offers.html", offers=get_all_offers())