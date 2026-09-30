import sqlite3

DATABASE = "data/evolvus.db"


def get_connection():
    connection = sqlite3.connect(DATABASE)
    connection.row_factory = sqlite3.Row
    return connection


def initialize_database():
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            username TEXT UNIQUE NOT NULL,
            password_hash TEXT NOT NULL,
            savecode TEXT NOT NULL,
            created_at TEXT NOT NULL,
            verified TEXT DEFAULT 'false' NOT NULL
        )
    """)

    connection.commit()
    connection.close()
