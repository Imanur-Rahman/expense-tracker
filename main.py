import argparse
from datetime import date

import db


parser = argparse.ArgumentParser()

sub = parser.add_subparsers(dest="command")
add_p = sub.add_parser("add")
add_l = sub.add_parser("list")
add_d = sub.add_parser("delete")
add_e = sub.add_parser("edit")
add_c = sub.add_parser("add-category")
sub.add_parser("categories")
sub.add_parser("tables")
add_p.add_argument("price", type=float)
add_p.add_argument("type")
add_p.add_argument("--note")
add_d.add_argument("expense_id", type=int)
add_e.add_argument("expense_id", type=int)
add_e.add_argument("price", type=float)
add_c.add_argument("name")

db.init_db()

args = parser.parse_args()

if args.command == "add":
    db.add_expense(args.price, args.type, date.today().isoformat(), args.note)
    print("Expense added")

elif args.command == "list":
    expenses = db.list_expenses()
    for expense in expenses:
        print(expense)
elif args.command == "delete":
    if db.delete_expense(args.expense_id):
        print("Deleted")
    else:
        print("Not found")

elif args.command == "edit":
    if db.update_expense(args.expense_id, args.price):
        print("Updated")
    else:
        print("Not found")

elif args.command == "add-category":
    if db.add_category(args.name):
        print("Category added")
    else:
        print("Category already exists")

elif args.command == "categories":
    for category in db.list_categories():
        print(category)

elif args.command == "tables":
    for table in db.list_tables():
        print(table)
