from database.database import get_connection
from datetime import datetime

def check_username(username):
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute(
        "SELECT 1 FROM users WHERE username = ? LIMIT 1",
        (username,)
    )

    exists = cursor.fetchone() is not None

    connection.close()

    return exists

def create_account(username, password_hash):
    connection = get_connection()
    cursor = connection.cursor()

    try:
        cursor.execute(
            """
            INSERT INTO users
            (username, password_hash, created_at)
            VALUES (?, ?, ?)
            """,
            (username, password_hash, datetime.now().isoformat())
        )

        connection.commit()
        return True

    except Exception:
        return False

    finally:
        connection.close()

def get_account(username):
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute(
        "SELECT * FROM users WHERE username = ?",
        (username,)
    )

    account = cursor.fetchone()

    connection.close()

    return account