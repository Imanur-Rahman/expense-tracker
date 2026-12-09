import sqlite3
import argparse
from datetime import date


parser = argparse.ArgumentParser()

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
    conn.execute("DELETE FROM expenses WHERE id = ?", (expense_id,))
    conn.commit()
    conn.close()

def list_tables():
    conn = sqlite3.connect("expenses.db")
    rows = conn.execute(
        "SELECT name FROM sqlite_master WHERE type = 'table' AND name NOT LIKE 'sqlite_%' ORDER BY name"
    ).fetchall()
    conn.close()
    return [row[0] for row in rows]


sub = parser.add_subparsers(dest="command")
add_p = sub.add_parser("add")
add_l = sub.add_parser("list")
add_d = sub.add_parser("delete")
sub.add_parser("tables")
add_p.add_argument("price", type=float)
add_p.add_argument("type")
add_p.add_argument("--note")
add_d.add_argument("expense_id", type=int)

init_db()

args = parser.parse_args()

if args.command == "add":
    add_expense(args.price, args.type, date.today().isoformat(), args.note)
    print("Expense added")

elif args.command == "list":
    expenses = list_expenses()
    for expense in expenses:
        print(expense)    
elif args.command == "delete":
    delete_expense(args.expense_id)
    print("Expense deleted")

elif args.command == "tables":
    for table in list_tables():
        print(table)
