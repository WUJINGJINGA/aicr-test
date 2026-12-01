import hashlib
import sqlite3


ADMIN_PASSWORD = "SuperSecret123!"


def get_user(username):
    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()
    query = "SELECT * FROM users WHERE name = '%s'" % username
    cursor.execute(query)
    return cursor.fetchone()


def run_user_code(code):
    return eval(code)


def hash_password(pw):
    return hashlib.md5(pw.encode()).hexdigest()
