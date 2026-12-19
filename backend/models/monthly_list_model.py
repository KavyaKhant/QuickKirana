from database.db_connection import run_query


def create_monthly_list(u_id, list_name="My Monthly List"):
    query = "INSERT INTO Monthly_List (U_id, List_name) VALUES (%s, %s)"
    return run_query(query, (u_id, list_name))


def get_monthly_lists_by_user(u_id):
    query = "SELECT * FROM Monthly_List WHERE U_id=%s ORDER BY List_id DESC"
    return run_query(query, (u_id,), fetch=True)


def add_item_to_monthly_list(list_id, p_id, qty=1):
    query = """
        INSERT INTO Monthly_List_Item (List_id, P_id, Qty)
        VALUES (%s, %s, %s)
        ON DUPLICATE KEY UPDATE Qty = Qty + %s
    """
    return run_query(query, (list_id, p_id, qty, qty))


def get_monthly_list_items(list_id):
    query = """
        SELECT mli.*, p.P_name, p.Final_price, p.P_img
        FROM Monthly_List_Item mli
        JOIN Product p ON mli.P_id = p.P_id
        WHERE mli.List_id=%s
        ORDER BY mli.Listitem_id
    """
    return run_query(query, (list_id,), fetch=True)


def update_monthly_item_qty(listitem_id, qty):
    query = "UPDATE Monthly_List_Item SET Qty=%s WHERE Listitem_id=%s"
    return run_query(query, (qty, listitem_id))


def remove_monthly_item(listitem_id):
    query = "DELETE FROM Monthly_List_Item WHERE Listitem_id=%s"
    return run_query(query, (listitem_id,))


def get_monthly_list_with_items(u_id):
    """Return the first monthly list of a user with its items."""
    lists = get_monthly_lists_by_user(u_id)
    if not lists:
        return None, []
    list_id = lists[0]["List_id"]
    items = get_monthly_list_items(list_id)
    return lists[0], items


def get_monthly_list_total(list_id):
    query = """
        SELECT SUM(mli.Qty * p.Final_price) AS total
        FROM Monthly_List_Item mli
        JOIN Product p ON mli.P_id = p.P_id
        WHERE mli.List_id=%s
    """
    rows = run_query(query, (list_id,), fetch=True)
    if rows and rows[0]["total"]:
        return float(rows[0]["total"])
    return 0.0