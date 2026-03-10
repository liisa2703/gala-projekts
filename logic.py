from storage import load_expenses, save_expenses

def add_expense(date, amount, category, description):
    expenses = load_expenses()

    expense = {
        "date": date,
        "amount": float(amount),
        "category": category,
        "description": description
    }

    expenses.append(expense)
    save_expenses(expenses)

def list_expenses():
    expenses = load_expenses()

    if not expenses:
        print("Nav izdevumu.")
        return

    for i, exp in enumerate(expenses, start=1):
        print(f"{i}. {exp['date']} | {exp['category']} | {exp['amount']} | {exp['description']}")

def delete_expense(index):
    expenses = load_expenses()

    if 0 <= index < len(expenses):
        expenses.pop(index)
        save_expenses(expenses)
        print("Izdevums dzēsts.")
    else:
        print("Nepareizs numurs.")

def filter_by_month(month):
    expenses = load_expenses()

    filtered = [e for e in expenses if e["date"].startswith(month)]

    for exp in filtered:
        print(f"{exp['date']} | {exp['category']} | {exp['amount']} | {exp['description']}")

def summary():
    expenses = load_expenses()

    categories = {}
    total = 0

    for exp in expenses:
        cat = exp["category"]
        amount = exp["amount"]

        categories[cat] = categories.get(cat, 0) + amount
        total += amount

    for cat, amount in categories.items():
        print(f"{cat}: {amount}")

    print(f"\nKopā: {total}")