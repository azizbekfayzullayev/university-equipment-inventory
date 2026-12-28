import sqlite3

DATABASE_PATH = 'db.sqlite3'

def get_db_connection():
    """Creates and returns a database connection."""
    return sqlite3.connect(DATABASE_PATH)
