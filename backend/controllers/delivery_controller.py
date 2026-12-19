from models.delivery_person_model import (
    get_delivery_person_by_user, get_assigned_orders,
    update_assign_status, get_delivery_history
)
from models.order_model import get_order_by_id, update_order_status
from database.db_connection import run_query


def get_dp_id(u_id):
    dp = get_delivery_person_by_user(u_id)
    return dp["Dp_id"] if dp else None


def assigned_orders(u_id):
    dp_id = get_dp_id(u_id)
    if not dp_id:
        return []
    return get_assigned_orders(dp_id)


def update_status(assign_id, new_status):
    ok = update_assign_status(assign_id, new_status)
    if not ok:
        return False

    # If delivered, also mark order delivered
    if new_status == "Delivered":
        rows = run_query(
            "SELECT O_id FROM Assign_Order WHERE Assign_Order_id=%s",
            (assign_id,), fetch=True
        )
        if rows:
            update_order_status(rows[0]["O_id"], "Delivered")
            run_query(
                "UPDATE Assign_Order SET Delivery_date=NOW() WHERE Assign_Order_id=%s",
                (assign_id,)
            )
    return True


def history(u_id):
    dp_id = get_dp_id(u_id)
    if not dp_id:
        return []
    return get_delivery_history(dp_id)