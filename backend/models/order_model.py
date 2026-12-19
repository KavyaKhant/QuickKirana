from database.db_connection import run_query


def create_order(u_id, cart_id, amount, address):
    query = """
        INSERT INTO `Order` (U_id, Cart_id, O_amt, O_address)
        VALUES (%s, %s, %s, %s)
    """
    return run_query(query, (u_id, cart_id, amount, address))


def add_order_item(o_id, p_id, quantity):
    query = """
        INSERT INTO Order_Item (P_id, O_id, Quantity)
        VALUES (%s, %s, %s)
    """
    return run_query(query, (p_id, o_id, quantity))


def get_order_by_id(o_id):
    query = """
        SELECT o.*, u.U_name, u.Contact_No
        FROM `Order` o
        JOIN `User` u ON o.U_id = u.U_id
        WHERE o.O_id=%s
    """
    rows = run_query(query, (o_id,), fetch=True)
    return rows[0] if rows else None


def get_orders_by_user(u_id):
    query = "SELECT * FROM `Order` WHERE U_id=%s ORDER BY O_date DESC"
    return run_query(query, (u_id,), fetch=True)


def get_all_orders():
    query = """
        SELECT o.*, u.U_name, u.Contact_No
        FROM `Order` o
        JOIN `User` u ON o.U_id = u.U_id
        ORDER BY o.O_date DESC
    """
    return run_query(query, fetch=True)


def get_order_items(o_id):
    query = """
        SELECT oi.*, p.P_name, p.Final_price, p.P_img
        FROM Order_Item oi
        JOIN Product p ON oi.P_id = p.P_id
        WHERE oi.O_id=%s
    """
    return run_query(query, (o_id,), fetch=True)


def update_order_status(o_id, status):
    query = "UPDATE `Order` SET OrderStatus=%s WHERE O_id=%s"
    return run_query(query, (status, o_id))


def update_payment_status(o_id, status):
    query = "UPDATE `Order` SET Pay_status=%s WHERE O_id=%s"
    return run_query(query, (status, o_id))


def cancel_order(o_id):
    query = "UPDATE `Order` SET OrderStatus='Cancelled' WHERE O_id=%s"
    return run_query(query, (o_id,))