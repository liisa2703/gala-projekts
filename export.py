import csv
from storage import load_expenses

def export_to_csv():
    expenses = load_expenses()

    with open("expenses.csv", "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)

        writer.writerow(["date", "amount", "category", "description"])

        for exp in expenses:
            writer.writerow([
                exp["date"],
                exp["amount"],
                exp["category"],
                exp["description"]
            ])

    print("Eksportēts uz expenses.csv")