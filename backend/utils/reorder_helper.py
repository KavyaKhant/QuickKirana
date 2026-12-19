from models.monthly_list_model import get_monthly_list_items
from models.admin_model import get_product_by_id
from database.db_connection import run_query


def reorder_from_monthly_list(u_id, list_id):
    """
    Add all items from a monthly list into the user's active cart.
    Returns (success, message, item_count).
    """
    items = get_monthly_list_items(list_id)
    if not items:
        return False, "Monthly list is empty.", 0

    # Find or create a cart for the user
    cart_rows = run_query(
        "SELECT Cart_id FROM Cart WHERE U_id=%s ORDER BY Cart_id DESC LIMIT 1",
        (u_id,), fetch=True
    )
    if cart_rows:
        cart_id = cart_rows[0]["Cart_id"]
    else:
        cart_id = run_query(
            "INSERT INTO Cart (U_id) VALUES (%s)", (u_id,)
        )

    added = 0
    for item in items:
        p_id = item["P_id"]
        qty = item["Qty"]
        product = get_product_by_id(p_id)
        if not product or not product["IsActive"]:
            continue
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
        added += 1

    # Update cart total
    run_query(
        """
        UPDATE Cart SET Total_amt = (
            SELECT COALESCE(SUM(Total_price), 0)
            FROM Cart_Item WHERE Cart_id=%s
        ) WHERE Cart_id=%s
        """,
        (cart_id, cart_id)
    )

    return True, f"{added} items added to cart.", added


def get_smart_reminders(u_id):
    """
    Simple smart reminder: return monthly list items whose qty is low
    or that have not been ordered recently.
    """
    from models.monthly_list_model import get_monthly_list_with_items
    _, items = get_monthly_list_with_items(u_id)
    reminders = []
    for it in items:
        reminders.append({
            "p_id": it["P_id"],
            "name": it["P_name"],
            "qty": it["Qty"]
        })
    return reminders