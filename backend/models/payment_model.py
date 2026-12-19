from database.db_connection import run_query


def create_payment(o_id, u_id, mode, amount, txn_id=None):
    query = """
        INSERT INTO Payment (O_id, U_id, P_mode, Amount, Transaction_id)
        VALUES (%s, %s, %s, %s, %s)
    """
    return run_query(query, (o_id, u_id, mode, amount, txn_id))


def update_payment_status(payment_id, status):
    query = "UPDATE Payment SET Payment_status=%s WHERE Payment_id=%s"
    return run_query(query, (status, payment_id))


def get_payment_by_order(o_id):
    query = "SELECT * FROM Payment WHERE O_id=%s ORDER BY Payment_id DESC"
    rows = run_query(query, (o_id,), fetch=True)
    return rows[0] if rows else None


def get_all_payments():
    query = """
        SELECT p.*, u.U_name
        FROM Payment p
        JOIN `User` u ON p.U_id = u.U_id
        ORDER BY p.Payment_id DESC
    """
    return run_query(query, fetch=True)