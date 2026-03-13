# database/db_handler.py

import mysql.connector
from ..config import DB_CONFIG  # ✅ Correct import for DB credentials

def connect_db():
    try:
        conn = mysql.connector.connect(**DB_CONFIG)
        return conn
    except mysql.connector.Error as err:
        print(f"[❌] Database connection failed: {err}")
        return None

def insert_file_metadata(filename, hash_value, path, uploaded_by):
    conn = connect_db()
    if conn:
        try:
            cursor = conn.cursor()
            query = """
                INSERT INTO file_metadata (filename, hash_value, storage_path, uploaded_by)
                VALUES (%s, %s, %s, %s)
            """
            cursor.execute(query, (filename, hash_value, path, uploaded_by))
            conn.commit()
            print("[✔] File metadata inserted into database.")
        except Exception as e:
            print(f"[❌] Insertion failed: {e}")
        finally:
            conn.close()

def log_action(user, action):
    conn = connect_db()
    if conn:
        try:
            cursor = conn.cursor()
            query = "INSERT INTO audit_log (user, action) VALUES (%s, %s)"
            cursor.execute(query, (user, action))
            conn.commit()
        except Exception as e:
            print(f"[❌] Logging failed: {e}")
        finally:
            conn.close()
