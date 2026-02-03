from db.db_config import get_db_connection
import time
import sqlite3
def execute_query(query, params=None):
    """Executes a query safely using a context manager."""
    try:
        with get_db_connection() as conn:
            cursor = conn.cursor()

            print(f"Executing Query: {query} with params: {params}")

            # Ensure params is a tuple, or execute without params
            if params:
                cursor.execute(query, params)
            else:
                cursor.execute(query)

            conn.commit()
            return cursor.fetchall()
    except Exception as e:
        print(f"Database Error: {e}")  # Logs error to the console
        raise
