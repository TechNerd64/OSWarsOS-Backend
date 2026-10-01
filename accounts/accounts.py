from genericpath import exists

from accounts.database import get_connection
from datetime import datetime

def check_username(username):
    try:
        connection = get_connection()
        cursor = connection.cursor()

        cursor.execute(
        "SELECT 1 FROM users WHERE username = ? LIMIT 1",
        (username,)
       )

        exists = cursor.fetchone() is not None
        return exists
    finally:
        connection.close()

def create_account(username, password_hash, save):
    connection = get_connection()
    try:
        cursor = connection.cursor()
        cursor.execute(
            """
            INSERT INTO users
            (username, password_hash, created_at, savecode)
            VALUES (?, ?, ?, ?)
            """,
            (username, password_hash, datetime.now().isoformat(), save)
        )
        connection.commit()
        return True
    except Exception as e:
        print(f"create_account error: {e}")
        return False
    finally:
        connection.close()


def get_account(username):
    try:
        connection = get_connection()
        cursor = connection.cursor()

        cursor.execute(
            "SELECT * FROM users WHERE username = ?",
            (username,)
        )

        account = cursor.fetchone()
        return account

    finally:
        connection.close()


def get_password_hash(username):
    connection = get_connection()
    try:
        cursor = connection.cursor()
        cursor.execute(
            "SELECT password_hash FROM users WHERE username = ?",
             (username,)
        )
        result = cursor.fetchone()
        return result[0] if result else None
    finally:
        connection.close()

def compare_hashes(username, scratch_hash):
        stored_hash = get_password_hash(username)
        return stored_hash == scratch_hash

def set_verified(username):
    connection = get_connection()

    try:
        cursor = connection.cursor()

        cursor.execute(
            "UPDATE users SET verified = 1 WHERE username = ?",
            (username,)
        )

        connection.commit()

    finally:
        connection.close()

def get_save(username):
    connection = get_connection()
    try:
        cursor = connection.cursor()
        cursor.execute(
            "SELECT savecode FROM users WHERE username = ?",
            (username,)
        )
        result = cursor.fetchone()
        return result[0] if result else None
    finally:
        connection.close()