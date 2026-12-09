import sqlite3


def get_connection():
    return sqlite3.connect("expenses.db")


def init_db():
    conn = get_connection()
    conn.execute("""
    CREATE TABLE IF NOT EXISTS expenses (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        price REAL NOT NULL,
        type TEXT NOT NULL,
        date TEXT NOT NULL,
        note TEXT
    )
    """)
    conn.execute("""
    CREATE TABLE IF NOT EXISTS categories (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL UNIQUE
    )
    """)
    conn.commit()
    conn.close()

def add_expense(price, type_, date, note=None):
    conn = get_connection()
    conn.execute(
        "INSERT INTO expenses (price, type, date, note) VALUES (?, ?, ?, ?)",
        (price, type_, date, note)
    )
    conn.commit()
    conn.close()

def list_expenses(type_=None, limit=None):
    query = "SELECT * FROM expenses"
    params = []
    if type_ is not None:
        query += " WHERE type = ?"
        params.append(type_)
    query += " ORDER BY id DESC"
    if limit is not None:
        query += " LIMIT ?"
        params.append(limit)
    conn = get_connection()
    rows = conn.execute(query, params).fetchall()
    conn.close()
    return rows

def delete_expense(expense_id):
    conn = get_connection()
    cursor = conn.execute("DELETE FROM expenses WHERE id = ?", (expense_id,))
    conn.commit()
    deleted = cursor.rowcount == 1
    conn.close()
    return deleted

def update_expense(expense_id, price):
    conn = get_connection()
    cursor = conn.execute("UPDATE expenses SET price = ? WHERE id = ?", (price, expense_id))
    conn.commit()
    updated = cursor.rowcount == 1
    conn.close()
    return updated

def add_category(name):
    conn = get_connection()
    try:
        conn.execute("INSERT INTO categories (name) VALUES (?)", (name,))
        conn.commit()
        added = True
    except sqlite3.IntegrityError:
        added = False
    conn.close()
    return added

def list_categories():
    conn = get_connection()
    rows = conn.execute("SELECT id, name FROM categories ORDER BY name").fetchall()
    conn.close()
    return rows

def list_tables():
    conn = get_connection()
    rows = conn.execute(
        "SELECT name FROM sqlite_master WHERE type = 'table' AND name NOT LIKE 'sqlite_%' ORDER BY name"
    ).fetchall()
    conn.close()
    return [row[0] for row in rows]
