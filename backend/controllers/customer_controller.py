from models.monthly_list_model import (
    create_monthly_list, get_monthly_lists_by_user, get_monthly_list_items,
    add_item_to_monthly_list, update_monthly_item_qty, remove_monthly_item,
    get_monthly_list_with_items, get_monthly_list_total
)
from models.admin_model import (
    get_all_categories, get_subcategories_by_category, get_all_products,
    get_product_by_id, search_products, get_all_offers
)
from models.feedback_model import add_feedback, get_feedback_by_user
from models.order_model import (
    create_order, add_order_item, get_orders_by_user, get_order_by_id,
    get_order_items, cancel_order
)
from models.payment_model import create_payment, get_payment_by_order
from database.db_connection import run_query
from utils.reorder_helper import reorder_from_monthly_list, get_smart_reminders
from utils.budget_helper import get_budget_status


# ---------- CATALOG ----------
def list_categories():
    return get_all_categories(active_only=True)


def list_subcategories(c_id):
    return get_subcategories_by_category(c_id)


def list_products():
    return get_all_products(active_only=True)


def product_detail(p_id):
    return get_product_by_id(p_id)


def search(keyword):
    if not keyword:
        return get_all_products(active_only=True)
    return search_products(keyword)


def list_offers():
    return get_all_offers()


# ---------- CART ----------
def get_or_create_cart(u_id):
    rows = run_query(
        "SELECT Cart_id FROM Cart WHERE U_id=%s ORDER BY Cart_id DESC LIMIT 1",
        (u_id,), fetch=True
    )
    if rows:
        return rows[0]["Cart_id"]
    return run_query("INSERT INTO Cart (U_id) VALUES (%s)", (u_id,))


def get_cart_items(u_id):
    cart_id = get_or_create_cart(u_id)
    items = run_query(
        """
        SELECT ci.*, p.P_name, p.Final_price, p.P_img
        FROM Cart_Item ci
        JOIN Product p ON ci.P_id = p.P_id
        WHERE ci.Cart_id=%s
        """,
        (cart_id,), fetch=True
    )
    total = run_query(
        "SELECT COALESCE(SUM(Total_price),0) AS t FROM Cart_Item WHERE Cart_id=%s",
        (cart_id,), fetch=True
    )
    cart_total = float(total[0]["t"]) if total else 0.0
    return cart_id, items or [], cart_total


def add_to_cart(u_id, p_id, qty=1):
    cart_id = get_or_create_cart(u_id)
    product = get_product_by_id(p_id)
    if not product:
        return False, "Product not found."
    total_price = float(product["Final_price"]) * qty
    run_query(
        """
        INSERT INTO Cart_Item (P_id, Cart_id, P_qty, Total_price)
        VALUES (%s, %s, %s, %s)
        ON DUPLICATE KEY UPDATE
            P_qty = P_qty + VALUES(P_qty),
            Total_price = Total_price + VALUES(Total_price)
        """,
        (p_id, cart_id, qty, total_price)
    )
    run_query(
        """
        UPDATE Cart SET Total_amt = (
            SELECT COALESCE(SUM(Total_price),0) FROM Cart_Item WHERE Cart_id=%s
        ) WHERE Cart_id=%s
        """,
        (cart_id, cart_id)
    )
    return True, "Item added to cart."


def remove_from_cart(cartitem_id):
    return run_query("DELETE FROM Cart_Item WHERE Cartitem_id=%s", (cartitem_id,))


# ---------- MONTHLY LIST ----------
def ensure_monthly_list(u_id):
    lists = get_monthly_lists_by_user(u_id)
    if lists:
        return lists[0]["List_id"]
    return create_monthly_list(u_id)


def get_monthly(u_id):
    list_obj, items = get_monthly_list_with_items(u_id)
    if not list_obj:
        list_id = ensure_monthly_list(u_id)
        list_obj = {"List_id": list_id, "List_name": "My Monthly List"}
        items = []
    total = get_monthly_list_total(list_obj["List_id"])
    return list_obj, items, total


def add_monthly_item(u_id, p_id, qty=1):
    list_id = ensure_monthly_list(u_id)
    return add_item_to_monthly_list(list_id, p_id, qty)


def update_monthly_qty(listitem_id, qty):
    if qty < 1:
        qty = 1
    return update_monthly_item_qty(listitem_id, qty)


def delete_monthly_item(listitem_id):
    return remove_monthly_item(listitem_id)


def reorder_monthly(u_id):
    list_id = ensure_monthly_list(u_id)
    return reorder_from_monthly_list(u_id, list_id)


# ---------- ORDERS ----------
def place_order(u_id, address, pay_mode="COD"):
    cart_id, items, total = get_cart_items(u_id)
    if not items:
        return None, "Cart is empty."

    o_id = create_order(u_id, cart_id, total, address)
    if not o_id:
        return None, "Could not create order."

    for it in items:
        add_order_item(o_id, it["P_id"], it["P_qty"])

    # Payment record
    txn_id = "TXN" + str(o_id).zfill(6)
    create_payment(o_id, u_id, pay_mode, total, txn_id)
    if pay_mode != "COD":
        from models.payment_model import update_payment_status
        rows = run_query(
            "SELECT Payment_id FROM Payment WHERE O_id=%s ORDER BY Payment_id DESC LIMIT 1",
            (o_id,), fetch=True
        )
        if rows:
            update_payment_status(rows[0]["Payment_id"], "Paid")
            from models.order_model import update_payment_status as ups
            ups(o_id, "Paid")

    # Clear cart items
    run_query("DELETE FROM Cart_Item WHERE Cart_id=%s", (cart_id,))
    run_query("UPDATE Cart SET Total_amt=0 WHERE Cart_id=%s", (cart_id,))

    return o_id, None


def my_orders(u_id):
    return get_orders_by_user(u_id)


def order_details(o_id):
    order = get_order_by_id(o_id)
    items = get_order_items(o_id)
    payment = get_payment_by_order(o_id)
    return order, items, payment


def cancel_my_order(o_id):
    return cancel_order(o_id)


# ---------- FEEDBACK ----------
def submit_feedback(p_id, u_id, rating, comment):
    return add_feedback(p_id, u_id, rating, comment)


def my_feedback(u_id):
    return get_feedback_by_user(u_id)


# ---------- BUDGET & REMINDERS ----------
def budget_info(u_id):
    return get_budget_status(u_id)


def reminders(u_id):
    return get_smart_reminders(u_id)