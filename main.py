import sqlite3
import argparse
from datetime import date


parser = argparse.ArgumentParser()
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

def add_expense(price, type_, date, note=None):
    conn = sqlite3.connect("expenses.db")
    conn.execute(
        "INSERT INTO expenses (price, type, date, note) VALUES (?, ?, ?, ?)",
        (price, type_, date, note)
    )
    conn.commit()
    conn.close()

def list_expenses():
    conn = sqlite3.connect("expenses.db")
    rows = conn.execute("SELECT * FROM expenses ORDER BY id DESC").fetchall()
    conn.close()
    return rows


sub = parser.add_subparsers(dest="command")
add_p = sub.add_parser("add")
add_l = sub.add_parser("list")
add_p.add_argument("price", type=float)
add_p.add_argument("type")
add_p.add_argument("--note")

args = parser.parse_args()

if args.command == "add":
    add_expense(args.price, args.type, date.today().isoformat(), args.note)
    print("Expense added")

elif args.command == "list":
    expenses = list_expenses()
    for expense in expenses:
        print(expense)    
