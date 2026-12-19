from database.db_connection import run_query


def add_feedback(p_id, u_id, rating, comment):
    query = """
        INSERT INTO Feedback (P_id, U_id, Rating, Comment)
        VALUES (%s, %s, %s, %s)
    """
    return run_query(query, (p_id, u_id, rating, comment))


def get_feedback_by_product(p_id):
    query = """
        SELECT f.*, u.U_name
        FROM Feedback f
        JOIN `User` u ON f.U_id = u.U_id
        WHERE f.P_id=%s
        ORDER BY f.Feedbackid DESC
    """
    return run_query(query, (p_id,), fetch=True)


def get_feedback_by_user(u_id):
    query = "SELECT * FROM Feedback WHERE U_id=%s ORDER BY Feedbackid DESC"
    return run_query(query, (u_id,), fetch=True)