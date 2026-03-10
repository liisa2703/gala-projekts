from logic import add_expense, list_expenses, delete_expense, filter_by_month, summary
from export import export_to_csv

def menu():
    while True:
        print("\n=== Izdevumu izsekotājs ===")
        print("1. Pievienot izdevumu")
        print("2. Parādīt izdevumus")
        print("3. Dzēst izdevumu")
        print("4. Filtrēt pēc mēneša")
        print("5. Kopsavilkums")
        print("6. Eksportēt CSV")
        print("0. Iziet")

        choice = input("Izvēle: ")

        if choice == "1":
            date = input("Datums (YYYY-MM-DD): ")
            amount = input("Summa: ")
            category = input("Kategorija: ")
            description = input("Apraksts: ")

            add_expense(date, amount, category, description)

        elif choice == "2":
            list_expenses()

        elif choice == "3":
            list_expenses()
            index = int(input("Ievadi dzēšamā izdevuma numuru: ")) - 1
            delete_expense(index)

        elif choice == "4":
            month = input("Ievadi mēnesi (YYYY-MM): ")
            filter_by_month(month)

        elif choice == "5":
            summary()

        elif choice == "6":
            export_to_csv()

        elif choice == "0":
            print("Programma beidz darbu.")
            break

        else:
            print("Nepareiza izvēle.")

if __name__ == "__main__":
    menu()