from models.admin_model import (
    add_category, get_all_categories, update_category, delete_category,
    add_subcategory, get_all_subcategories, update_subcategory, delete_subcategory,
    add_product, get_all_products, get_product_by_id, update_product, delete_product,
    add_offer, get_all_offers, toggle_offer, delete_offer,
    get_all_feedback, delete_feedback
)
from models.user_model import (
    get_all_users, toggle_user_active, delete_user
)
from models.delivery_person_model import (
    get_all_delivery_persons, toggle_delivery_person
)
from models.order_model import (
    get_all_orders, update_order_status, update_payment_status
)
from models.payment_model import get_all_payments
from database.db_connection import run_query


# ---------- DASHBOARD STATS ----------
def get_dashboard_stats():
    orders = run_query("SELECT COUNT(*) AS c FROM `Order`", fetch=True)
    users = run_query(
        "SELECT COUNT(*) AS c FROM `User` u JOIN Role r ON u.Role_id=r.Role_id WHERE r.Rolename='Customer'",
        fetch=True
    )
    products = run_query("SELECT COUNT(*) AS c FROM Product WHERE IsActive=TRUE", fetch=True)
    revenue = run_query(
        "SELECT COALESCE(SUM(O_amt),0) AS s FROM `Order` WHERE OrderStatus='Delivered'",
        fetch=True
    )
    return {
        "total_orders": orders[0]["c"] if orders else 0,
        "total_customers": users[0]["c"] if users else 0,
        "total_products": products[0]["c"] if products else 0,
        "total_revenue": float(revenue[0]["s"]) if revenue else 0.0
    }


# ---------- ORDERS ----------
def list_orders():
    return get_all_orders()


def change_order_status(o_id, status):
    return update_order_status(o_id, status)


def change_payment_status(o_id, status):
    return update_payment_status(o_id, status)


def list_payments():
    return get_all_payments()


# ---------- DELIVERY STAFF ----------
def list_delivery_persons():
    return get_all_delivery_persons()


def toggle_staff(dp_id, active):
    return toggle_delivery_person(dp_id, active)


# ---------- USERS ----------
def list_users():
    return get_all_users()


def toggle_user(u_id, active):
    return toggle_user_active(u_id, active)


def remove_user(u_id):
    return delete_user(u_id)


# ---------- FEEDBACK ----------
def list_feedback():
    return get_all_feedback()


def remove_feedback(fid):
    return delete_feedback(fid)


# ---------- REPORTS ----------
def get_reports():
    monthly = run_query(
        """
        SELECT DATE_FORMAT(O_date, '%Y-%m') AS month,
               COUNT(*) AS orders,
               SUM(O_amt) AS revenue
        FROM `Order`
        WHERE OrderStatus='Delivered'
        GROUP BY DATE_FORMAT(O_date, '%Y-%m')
        ORDER BY month DESC
        """,
        fetch=True
    )
    return monthly or []