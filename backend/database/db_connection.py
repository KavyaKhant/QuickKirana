import mysql.connector
from mysql.connector import Error
from config import Config


def get_connection():
    """Open and return a MySQL connection."""
    try:
        connection = mysql.connector.connect(
            host=Config.DB_HOST,
            user=Config.DB_USER,
            password=Config.DB_PASSWORD,
            database=Config.DB_NAME,
            port=Config.DB_PORT
        )
        return connection
    except Error as e:
        print("Database connection failed:", e)
        return None


def close_connection(connection):
    """Close a MySQL connection safely."""
    if connection is not None and connection.is_connected():
        connection.close()


def run_query(query, params=None, fetch=False):
    """
    Helper to run INSERT/UPDATE/DELETE or SELECT.
    fetch=True returns rows, otherwise returns lastrowid / affected rows.
    """
    conn = get_connection()
    if conn is None:
        return None

    cursor = conn.cursor(dictionary=True)
    try:
        cursor.execute(query, params or ())
        if fetch:
            result = cursor.fetchall()
        else:
            conn.commit()
            result = cursor.lastrowid
        return result
    except Error as e:
        print("Query error:", e)
        conn.rollback()
        return None
    finally:
        cursor.close()
        close_connection(conn)