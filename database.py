import sqlite3

DB_NAME = "database.db"


def connect():
    return sqlite3.connect(DB_NAME)


# ================= TABLES ================= #

def create_tables():
    conn = connect()
    cur = conn.cursor()

    cur.execute("""
    CREATE TABLE IF NOT EXISTS users(
        user_id INTEGER PRIMARY KEY,
        full_name TEXT,
        username TEXT,
        balance INTEGER DEFAULT 0,
        referrals INTEGER DEFAULT 0,
        referrer INTEGER
    )
    """)

    cur.execute("""
    CREATE TABLE IF NOT EXISTS promos(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        category TEXT,
        code TEXT,
        used INTEGER DEFAULT 0
    )
    """)

    conn.commit()
    conn.close()


# ================= USERS ================= #

def user_exists(user_id):
    conn = connect()
    cur = conn.cursor()

    cur.execute(
        "SELECT user_id FROM users WHERE user_id=?",
        (user_id,)
    )

    result = cur.fetchone()

    conn.close()

    return result is not None


def add_user(user_id, full_name, username, referrer=None):
    conn = connect()
    cur = conn.cursor()

    cur.execute(
        "SELECT user_id FROM users WHERE user_id=?",
        (user_id,)
    )

    if cur.fetchone() is None:

        cur.execute("""
        INSERT INTO users(
            user_id,
            full_name,
            username,
            referrer
        )
        VALUES(?,?,?,?)
        """, (
            user_id,
            full_name,
            username,
            referrer
        ))

        if referrer and referrer != user_id:

            cur.execute(
                "SELECT user_id FROM users WHERE user_id=?",
                (referrer,)
            )

            if cur.fetchone():

                cur.execute("""
                UPDATE users
                SET
                    balance = balance + 1000,
                    referrals = referrals + 1
                WHERE user_id=?
                """, (referrer,))

    conn.commit()
    conn.close()


def get_balance(user_id):
    conn = connect()
    cur = conn.cursor()

    cur.execute(
        "SELECT balance FROM users WHERE user_id=?",
        (user_id,)
    )

    row = cur.fetchone()

    conn.close()

    return row[0] if row else 0


def update_balance(user_id, amount):
    conn = connect()
    cur = conn.cursor()

    cur.execute(
        "UPDATE users SET balance=balance+? WHERE user_id=?",
        (amount, user_id)
    )

    conn.commit()
    conn.close()


def spend_balance(user_id, amount):
    conn = connect()
    cur = conn.cursor()

    cur.execute(
        "SELECT balance FROM users WHERE user_id=?",
        (user_id,)
    )

    row = cur.fetchone()

    if row is None:
        conn.close()
        return False

    if row[0] < amount:
        conn.close()
        return False

    cur.execute(
        "UPDATE users SET balance=balance-? WHERE user_id=?",
        (amount, user_id)
    )

    conn.commit()
    conn.close()

    return True


def get_referrals(user_id):
    conn = connect()
    cur = conn.cursor()

    cur.execute(
        "SELECT referrals FROM users WHERE user_id=?",
        (user_id,)
    )

    row = cur.fetchone()

    conn.close()

    return row[0] if row else 0


def get_user(user_id):
    conn = connect()
    cur = conn.cursor()

    cur.execute("""
    SELECT
        full_name,
        username,
        balance,
        referrals
    FROM users
    WHERE user_id=?
    """, (user_id,))

    row = cur.fetchone()

    conn.close()

    return row


# ================= PROMOS ================= #

def add_promo(category, code):
    conn = connect()
    cur = conn.cursor()

    cur.execute(
        "INSERT INTO promos(category, code) VALUES(?,?)",
        (category, code)
    )

    conn.commit()
    conn.close()


def get_promo(category):
    conn = connect()
    cur = conn.cursor()

    cur.execute("""
    SELECT id, code
    FROM promos
    WHERE category=? AND used=0
    ORDER BY id
    LIMIT 1
    """, (category,))

    row = cur.fetchone()

    if row is None:
        conn.close()
        return None

    promo_id, code = row

    cur.execute(
        "UPDATE promos SET used=1 WHERE id=?",
        (promo_id,)
    )

    conn.commit()
    conn.close()

    return code


def get_unused_promos(category):
    conn = connect()
    cur = conn.cursor()

    cur.execute("""
    SELECT COUNT(*)
    FROM promos
    WHERE category=? AND used=0
    """, (category,))

    count = cur.fetchone()[0]

    conn.close()

    return count


# ================= START ================= #

create_tables()
