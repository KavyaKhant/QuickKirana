from database.db_connection import run_query


# ---------- CATEGORY ----------
def add_category(name):
    return run_query("INSERT INTO Category (C_name) VALUES (%s)", (name,))


def get_all_categories(active_only=True):
    if active_only:
        return run_query("SELECT * FROM Category WHERE Isactive=TRUE ORDER BY C_id", fetch=True)
    return run_query("SELECT * FROM Category ORDER BY C_id", fetch=True)


def update_category(c_id, name, isactive):
    query = "UPDATE Category SET C_name=%s, Isactive=%s WHERE C_id=%s"
    return run_query(query, (name, isactive, c_id))


def delete_category(c_id):
    return run_query("DELETE FROM Category WHERE C_id=%s", (c_id,))


# ---------- SUBCATEGORY ----------
def add_subcategory(c_id, name):
    query = "INSERT INTO SubCategory (C_id, Subcate_name) VALUES (%s, %s)"
    return run_query(query, (c_id, name))


def get_subcategories_by_category(c_id):
    query = "SELECT * FROM SubCategory WHERE C_id=%s AND Isactive=TRUE"
    return run_query(query, (c_id,), fetch=True)


def get_all_subcategories():
    query = """
        SELECT sc.*, c.C_name
        FROM SubCategory sc
        JOIN Category c ON sc.C_id = c.C_id
        ORDER BY sc.Subcate_id
    """
    return run_query(query, fetch=True)


def update_subcategory(subcate_id, name, isactive):
    query = "UPDATE SubCategory SET Subcate_name=%s, Isactive=%s WHERE Subcate_id=%s"
    return run_query(query, (name, isactive, subcate_id))


def delete_subcategory(subcate_id):
    return run_query("DELETE FROM SubCategory WHERE Subcate_id=%s", (subcate_id,))


# ---------- BRAND ----------
def add_brand(name):
    return run_query("INSERT INTO Brand (Brand_name) VALUES (%s)", (name,))


def get_all_brands():
    return run_query("SELECT * FROM Brand ORDER BY Brand_id", fetch=True)


# ---------- PRODUCT ----------
def add_product(subcate_id, brand_id, name, price, disc, desc,
                img, stock, final_price, expiry_date=None):
    query = """
        INSERT INTO Product
        (Subcate_id, Brand_id, P_name, Price, P_disc, P_desc, P_img,
         StockQty, Final_price, Expiry_date)
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
    """
    return run_query(query, (subcate_id, brand_id, name, price, disc,
                             desc, img, stock, final_price, expiry_date))


def get_all_products(active_only=True):
    base = """
        SELECT p.*, sc.Subcate_name, c.C_name, b.Brand_name
        FROM Product p
        JOIN SubCategory sc ON p.Subcate_id = sc.Subcate_id
        JOIN Category c ON sc.C_id = c.C_id
        LEFT JOIN Brand b ON p.Brand_id = b.Brand_id
    """
    if active_only:
        base += " WHERE p.IsActive=TRUE"
    base += " ORDER BY p.P_id DESC"
    return run_query(base, fetch=True)


def get_product_by_id(p_id):
    query = """
        SELECT p.*, sc.Subcate_name, c.C_name, b.Brand_name
        FROM Product p
        JOIN SubCategory sc ON p.Subcate_id = sc.Subcate_id
        JOIN Category c ON sc.C_id = c.C_id
        LEFT JOIN Brand b ON p.Brand_id = b.Brand_id
        WHERE p.P_id=%s
    """
    rows = run_query(query, (p_id,), fetch=True)
    return rows[0] if rows else None


def update_product(p_id, name, price, disc, stock, final_price, isactive):
    query = """
        UPDATE Product
        SET P_name=%s, Price=%s, P_disc=%s, StockQty=%s,
            Final_price=%s, IsActive=%s
        WHERE P_id=%s
    """
    return run_query(query, (name, price, disc, stock, final_price, isactive, p_id))


def delete_product(p_id):
    return run_query("DELETE FROM Product WHERE P_id=%s", (p_id,))


def search_products(keyword):
    query = """
        SELECT p.*, sc.Subcate_name
        FROM Product p
        JOIN SubCategory sc ON p.Subcate_id = sc.Subcate_id
        WHERE p.IsActive=TRUE AND p.P_name LIKE %s
        ORDER BY p.P_name
    """
    return run_query(query, ("%" + keyword + "%",), fetch=True)


# ---------- OFFER ----------
def add_offer(p_id, title, desc, disc_pct, start_date, end_date):
    query = """
        INSERT INTO Offer (P_id, Offer_title, Offer_desc, Disc_pct,
                           Start_date, End_date)
        VALUES (%s, %s, %s, %s, %s, %s)
    """
    return run_query(query, (p_id, title, desc, disc_pct, start_date, end_date))


def get_all_offers():
    query = """
        SELECT o.*, p.P_name
        FROM Offer o
        JOIN Product p ON o.P_id = p.P_id
        ORDER BY o.Offer_id DESC
    """
    return run_query(query, fetch=True)


def toggle_offer(offer_id, isactive):
    query = "UPDATE Offer SET Isactive=%s WHERE Offer_id=%s"
    return run_query(query, (isactive, offer_id))


def delete_offer(offer_id):
    return run_query("DELETE FROM Offer WHERE Offer_id=%s", (offer_id,))


# ---------- FEEDBACK ----------
def get_all_feedback():
    query = """
        SELECT f.*, u.U_name, p.P_name
        FROM Feedback f
        JOIN `User` u ON f.U_id = u.U_id
        JOIN Product p ON f.P_id = p.P_id
        ORDER BY f.Feedbackid DESC
    """
    return run_query(query, fetch=True)


def delete_feedback(feedback_id):
    return run_query("DELETE FROM Feedback WHERE Feedbackid=%s", (feedback_id,))