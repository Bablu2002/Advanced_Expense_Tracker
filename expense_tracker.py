import sqlite3
from datetime import datetime
import csv

conn = sqlite3.connect("expenses.db")
coursor = conn.cursor()

coursor.execute("""
create table if not exists expenses (
id integer primary key autoincrement,
amount real check(amount > 0),
category text Not null,
note text,
date text not null
)""")

conn.commit()
print("Database Ready")

def add_expense(amount, category, note):
    date_str = datetime.now().strftime("%Y-%m-%d")

    coursor.execute(" Insert into expenses (amount, category, note, date) values (?,?,?,?)",
                    (amount, category, note, date_str))
    conn.commit()
    print("Expenses Added Successfully!")

def view_expenses():
    coursor.execute("select * from expenses order by date desc")
    rows = coursor.fetchall()

    print("\n All Expenses:")
    for r in rows:
        print(f"{r[0]}. ₹{r[1]} | {r[2]} | {r[3]} | {r[4]}")

def update_expenses(exp_id, new_amount):
    coursor.execute("update expenses set amount = ? where id = ?", (new_amount, exp_id))
    conn.commit()
    print("Expense Updated successfully!")

def delete_expense(exp_id):
    coursor.execute("delete from expenses where id = ?", (exp_id,))
    conn.commit()
    print("Expenses Deleted Successfully!")

def monthly_symmary():
    coursor.execute("""
    select strftime('%Y-%M', date) as month, sum(amount)
    from expenses
    Group by month
    order by month desc""")

    rows = coursor.fetchall()
    print("\n Monthly Summary:")
    for m, total in rows:
        print(f"{m}: ₹{total}")

def category_summary():
    coursor.execute("""
    select category, sum(amount) 
    from expenses
    group by category
    order by sum(amount) Desc """)

    rows  = coursor.fetchall()
    print("\n Category Summary:")
    for cat, total in rows:
        print(f"{cat}: ₹{total}")

def export_csv():
    coursor.execute("Select * from expenses order by date desc")
    rows = coursor.fetchall()

    with open("expense_export.csv", "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["ID", "Amount", "Category", "Note", "Date"])
        writer.writerows(rows)

    print("Exported to expenses_export.csv")

def menu():
    while True:
        print("\n==== Advanced Expense Tracker ====")
        print("1. Add Expenses")
        print("2. View All expenses")
        print("3. Update Expneses")
        print("4. Delete Expenses")
        print("5. Monthly Expenses")
        print("6. category Summary")
        print("7. export to csv")
        print("8. Exit")

        choice = input("Enter Your Choice: ")

        if choice == "1":
            try:
                amount = float(input("Amount: ₹"))
                category = input("category (Food/Travel/Bills/shopping/other): ")
                note = input("Note: ")
                add_expense(amount, category, note)
            except ValueError:
                print("Invalid amount!")
        elif choice == "2":
            view_expenses()

        elif choice == "3":
            exp_id = int(input("Enter expense ID to update: "))
            new_amount = float(input("New amount: ₹"))
            update_expenses(exp_id,new_amount)
        
        elif choice == "4":
            exp_id = int(input("Enter expense ID to delete: "))
            delete_expense(exp_id)

        elif choice == "5":
            monthly_symmary()

        elif choice == "6":
            category_summary()

        elif choice == "7":
            export_csv()

        elif choice == "8":
            print("Exiting... Goodbye!")
            break

        else:
            print("Invalid option")

if __name__=="__main__":
    menu()
    conn.close()
