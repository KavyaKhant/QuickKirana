from database.db_connection import run_query


def add_delivery_person(u_id, name, address, email, password, contact, vehicle):
    query = """
        INSERT INTO Delivery_Person
        (U_id, Dp_name, Address, Email_id, Password, Contact_no, Vehicle_no)
        VALUES (%s, %s, %s, %s, %s, %s, %s)
    """
    return run_query(query, (u_id, name, address, email, password, contact, vehicle))


def get_delivery_person_by_user(u_id):
    query = "SELECT * FROM Delivery_Person WHERE U_id=%s"
    rows = run_query(query, (u_id,), fetch=True)
    return rows[0] if rows else None


def get_all_delivery_persons():
    return run_query("SELECT * FROM Delivery_Person ORDER BY Dp_id DESC", fetch=True)


def toggle_delivery_person(dp_id, is_active):
    query = "UPDATE Delivery_Person SET Is_active=%s WHERE Dp_id=%s"
    return run_query(query, (is_active, dp_id))


def assign_order(o_id, dp_id):
    query = """
        INSERT INTO Assign_Order (O_id, Dp_id)
        VALUES (%s, %s)
    """
    return run_query(query, (o_id, dp_id))


def get_assigned_orders(dp_id):
    query = """
        SELECT ao.*, o.O_amt, o.O_address, o.OrderStatus, u.U_name
        FROM Assign_Order ao
        JOIN `Order` o ON ao.O_id = o.O_id
        JOIN `User` u ON o.U_id = u.U_id
        WHERE ao.Dp_id=%s
        ORDER BY ao.Assign_date DESC
    """
    return run_query(query, (dp_id,), fetch=True)


def update_assign_status(assign_id, status):
    query = "UPDATE Assign_Order SET Assign_status=%s WHERE Assign_Order_id=%s"
    return run_query(query, (status, assign_id))


def get_delivery_history(dp_id):
    query = """
        SELECT ao.*, o.O_amt, u.U_name
        FROM Assign_Order ao
        JOIN `Order` o ON ao.O_id = o.O_id
        JOIN `User` u ON o.U_id = u.U_id
        WHERE ao.Dp_id=%s AND ao.Assign_status='Delivered'
        ORDER BY ao.Delivery_date DESC
    """
    return run_query(query, (dp_id,), fetch=True)