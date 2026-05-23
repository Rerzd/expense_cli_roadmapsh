import json
import datetime

EXPENSES_FILE = "expenses.json"

def load_expenses():
    try:
        with open(EXPENSES_FILE, "r") as f:
            return json.load(f)
    except FileNotFoundError:
        return []
    
def save_expenses(expenses):
    with open(EXPENSES_FILE, "w") as f:
        return json.dump(expenses, f, indent = 4)
    
def add_expense( description, amount):

    expenses = load_expenses()

    next_id = max((e["is"] for e in expenses), default = 0)

    expense = {"id": len(expenses) + 1,
               "date": datetime.date.today().isoformat(), 
               "amount": amount,
               "description": description}
    expenses.append(expense)
    save_expenses(expenses)

def delete_expense(id):

    expenses = load_expenses()
    found = False
    
    for expense in expenses:
        if expense["id"] == id:
            expenses.remove(expense)
            found = True

    if not found:
        return "expense not found"
    save_expenses(expenses)

def update_expense(id, new_amount, new_descr):

    expenses =load_expenses()
    found = False 

    for expense in expenses:
        if expense["id"] == id:
            if new_descr is not None:
                expense["description"] = new_descr
            if new_amount is not None:
                expense["amount"] = new_amount
            found = True

    if not found:
        return "expense not found"
    save_expenses(expenses)


def list_expenses():
    
    expenses = load_expenses()

    print(f"\n Sure! This are the current expenses that you have:")
    print(expenses)

