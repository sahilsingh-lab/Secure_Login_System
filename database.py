import sqlite3
from werkzeug.security import generate_password_hash

DATABASE = "instance/users.db"


def get_db():

    conn = sqlite3.connect(DATABASE)

    conn.row_factory = sqlite3.Row

    return conn


def init_db():

    conn = get_db()

    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS users(

        id INTEGER PRIMARY KEY AUTOINCREMENT,

        username TEXT UNIQUE NOT NULL,

        email TEXT UNIQUE NOT NULL,

        password TEXT NOT NULL,

        secret_key TEXT NOT NULL,

        remember_token TEXT,

        failed_attempts INTEGER DEFAULT 0,

        is_locked INTEGER DEFAULT 0,

        two_factor_enabled INTEGER DEFAULT 0

    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS login_logs(

        id INTEGER PRIMARY KEY AUTOINCREMENT,

        email TEXT,

        status TEXT,

        ip_address TEXT,

        timestamp DATETIME DEFAULT CURRENT_TIMESTAMP

    )
    """)

    conn.commit()

    conn.close()


def create_user(username, email, password, secret_key):

    conn = get_db()

    cursor = conn.cursor()

    hashed_password = generate_password_hash(password)

    cursor.execute(
        """
    INSERT INTO users
    (
    username,
    email,
    password,
    secret_key
    )
    VALUES(?,?,?,?)

    """,
        (username, email, hashed_password, secret_key),
    )

    conn.commit()

    conn.close()


def get_user_by_email(email):

    conn = get_db()

    user = conn.execute("SELECT * FROM users WHERE email=?", (email,)).fetchone()

    conn.close()

    return user


def get_user_by_id(user_id):

    conn = get_db()

    user = conn.execute("SELECT * FROM users WHERE id=?", (user_id,)).fetchone()

    conn.close()

    return user


def update_failed_attempts(email, attempts):

    conn = get_db()

    conn.execute(
        """
        UPDATE users
        SET failed_attempts=?
        WHERE email=?

        """,
        (attempts, email),
    )

    conn.commit()

    conn.close()


def lock_user(email):

    conn = get_db()

    conn.execute(
        """
        UPDATE users
        SET is_locked=1
        WHERE email=?

        """,
        (email,),
    )

    conn.commit()

    conn.close()


def enable_2fa(user_id):

    conn = get_db()

    conn.execute(
        """
        UPDATE users
        SET two_factor_enabled=1
        WHERE id=?

        """,
        (user_id,),
    )

    conn.commit()

    conn.close()


def add_login_log(email, status, ip):

    conn = get_db()

    conn.execute(
        """
        INSERT INTO login_logs
        (
        email,
        status,
        ip_address
        )

        VALUES(?,?,?)

        """,
        (email, status, ip),
    )

    conn.commit()

    conn.close()
