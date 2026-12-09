import sqlite3


def init_db():
    conn = sqlite3.connect("expenses.db")
    conn.execute("""
    CREATE TABLE IF NOT EXISTS expenses (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        price REAL NOT NULL,
        type TEXT NOT NULL,
        date TEXT NOT NULL,
        note TEXT
    )
    """)
    conn.commit()
    conn.close()

def add_expense(price, type_, date, note=None):
    conn = sqlite3.connect("expenses.db")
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
    conn = sqlite3.connect("expenses.db")
    rows = conn.execute(query, params).fetchall()
    conn.close()
    return rows

def delete_expense(expense_id):
    conn = sqlite3.connect("expenses.db")
    cursor = conn.execute("DELETE FROM expenses WHERE id = ?", (expense_id,))
    conn.commit()
    deleted = cursor.rowcount == 1
    conn.close()
    return deleted

def list_tables():
    conn = sqlite3.connect("expenses.db")
    rows = conn.execute(
        "SELECT name FROM sqlite_master WHERE type = 'table' AND name NOT LIKE 'sqlite_%' ORDER BY name"
    ).fetchall()
    conn.close()
    return [row[0] for row in rows]
