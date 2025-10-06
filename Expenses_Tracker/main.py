import json
import os
import datetime
import argparse


filename = "expenses.json"
try:
    if not os.path.exists(filename):

        with open(filename, "w") as f:
            json.dump([], f, indent=2)
        print(f"Successfully created an empty JSON file: {filename}")
except IOError as e:
    print(f"An error occurred while creating the file: {e}")


def add_expense(amount, date, description):
    """Add a new expense to the JSON file."""
    with open(filename, "r+") as f:
        expenses = json.load(f)
        expense_id = expenses[-1]["id"] + 1 if expenses else 1
        expenses.append(
            {
                "id": expense_id,
                "amount": amount,
                "date": date,
                "description": description,
            }
        )
        f.seek(0)
        json.dump(expenses, f, indent=2)
        f.truncate()
    print(f"Added expense with ID {expense_id}")


def modify_expense(expense_id, amount, date, description):
    with open(filename, "r+") as f:
        expenses = json.load(f)
        for expense in expenses:
            if expense["id"] == expense_id:
                if amount is not None:
                    expense["amount"] = amount
                if date is not None:
                    expense["date"] = date
                if description is not None:
                    expense["description"] = description
                break
        else:
            print(f"No expense found with ID {expense_id}")
            return
        f.seek(0)
        json.dump(expenses, f, indent=2)
        f.truncate()
    print(f"Modified expense with ID {expense_id}")


def delete_expense(expense_id):
    with open(filename, "r+") as f:
        expenses = json.load(f)
        expenses = [expense for expense in expenses if expense["id"] != expense_id]
        f.seek(0)
        json.dump(expenses, f, indent=2)
        f.truncate()
    print(f"Deleted expense with ID {expense_id}")


def view_expenses():
    with open(filename, "r") as f:
        expenses = json.load(f)
        for expense in expenses:
            print(
                f"ID: {expense['id']}, Amount: {expense['amount']}, Date: {expense['date']}, Description: {expense['description']}"
            )


def main():
    parser = argparse.ArgumentParser(description="Expenses Tracker")
    subparser = parser.add_subparsers(dest="commands")
    # Inititalizing  the args parsers
    parser_add = subparser.add_parser("add", help="Add a new expense")
    parser_add.add_argument("amount", type=float, help="Amount of the expense")
    parser_add.add_argument(
        "date", type=str, help="Date of the expense in YYYY-MM-DD format"
    )
    parser_add.add_argument("description", type=str, help="Description of the expense")

    parser_modify = subparser.add_parser("modify", help="Modify an existing expense")
    parser_modify.add_argument("id", type=int, help="ID of the expense to modify")
    parser_modify.add_argument(
        "-a", "--amount", type=float, help="New amount of the expense"
    )
    parser_modify.add_argument(
        "-d", "--date", type=str, help="New date of the expense in YYYY-MM-DD format"
    )
    parser_modify.add_argument(
        "-desc", "--description", type=str, help="New description of the expense"
    )

    parser_delete = subparser.add_parser(
        "remove", "-rm", help="Remove an existing expense"
    )
    parser_delete.add_argument("id", type=int, help="ID of the expense to delete")
    parser_delete.add_argument(
        "-A", "--all", action="store_true", help="Delete all expenses"
    )

    parser_view = subparser.add_parser("view", help="View all expenses")
    args = parser.parse_args()

    if args.commands == "add":
        add_expense(args.amount, args.date, args.description)
    elif args.commands == "modify":
        modify_expense(args.id, args.amount, args.date, args.description)
    elif args.commands == "remove":
        if args.all:
            confirm = input("Are you sure you want to delete all expenses? (yes/no): ")
            if confirm.lower() == "yes":
                with open(filename, "w"):
                    json.dump([], f, indent=2)
                print("All expenses have been deleted.")
            else:
                print("Operation cancelled.")
        else:
            delete_expense(args.id)
    elif args.commands == "view":
        view_expenses()
    else:
        parser.print_help()


if __name__ == "__main__":
    main()
