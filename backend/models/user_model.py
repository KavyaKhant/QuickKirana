from database.db_connection import run_query


def create_user(role_id, name, password, email, address="",
                gender="Other", pincode="", contact=""):
    query = """
        INSERT INTO `User` (Role_id, U_name, Password, Email_id, Address,
                            Gender, Pincode, Contact_No)
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
    """
    return run_query(query, (role_id, name, password, email, address,
                             gender, pincode, contact))


def get_user_by_email(email):
    query = "SELECT * FROM `User` WHERE Email_id = %s"
    rows = run_query(query, (email,), fetch=True)
    return rows[0] if rows else None


def get_user_by_id(u_id):
    query = "SELECT * FROM `User` WHERE U_id = %s"
    rows = run_query(query, (u_id,), fetch=True)
    return rows[0] if rows else None


def update_user_profile(u_id, name, address, pincode, contact):
    query = """
        UPDATE `User` SET U_name=%s, Address=%s, Pincode=%s, Contact_No=%s
        WHERE U_id=%s
    """
    return run_query(query, (name, address, pincode, contact, u_id))


def update_user_password(u_id, new_password):
    query = "UPDATE `User` SET Password=%s WHERE U_id=%s"
    return run_query(query, (new_password, u_id))


def get_all_users():
    query = """
        SELECT u.U_id, u.U_name, u.Email_id, u.Contact_No, u.Address,
               u.Isactive, r.Rolename
        FROM `User` u
        JOIN Role r ON u.Role_id = r.Role_id
        ORDER BY u.U_id DESC
    """
    return run_query(query, fetch=True)


def toggle_user_active(u_id, is_active):
    query = "UPDATE `User` SET Isactive=%s WHERE U_id=%s"
    return run_query(query, (is_active, u_id))


def delete_user(u_id):
    query = "DELETE FROM `User` WHERE U_id=%s"
    return run_query(query, (u_id,))


def get_role_id(role_name):
    query = "SELECT Role_id FROM Role WHERE Rolename=%s"
    rows = run_query(query, (role_name,), fetch=True)
    return rows[0]["Role_id"] if rows else None