import tkinter as tk
from tkinter import messagebox
import sqlite3

# Database setup
conn = sqlite3.connect("expenses.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS expenses (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    amount REAL,
    category TEXT
)
""")
conn.commit()

# Functions
def add_expense():
    amount = amount_entry.get()
    category = category_entry.get()

    if amount == "" or category == "":
        messagebox.showerror("Error", "Please fill all fields")
        return

    cursor.execute("INSERT INTO expenses (amount, category) VALUES (?, ?)", (amount, category))
    conn.commit()
    messagebox.showinfo("Success", "Expense Added")
    clear_fields()
    view_expenses()

def view_expenses():
    listbox.delete(0, tk.END)
    cursor.execute("SELECT * FROM expenses")
    rows = cursor.fetchall()

    total = 0
    for row in rows:
        listbox.insert(tk.END, f"{row[0]} | ₹{row[1]} | {row[2]}")
        total += row[1]

    total_label.config(text=f"Total: ₹{total}")

def delete_expense():
    selected = listbox.get(tk.ACTIVE)
    if selected == "":
        return

    expense_id = selected.split("|")[0].strip()
    cursor.execute("DELETE FROM expenses WHERE id=?", (expense_id,))
    conn.commit()
    view_expenses()

def clear_fields():
    amount_entry.delete(0, tk.END)
    category_entry.delete(0, tk.END)

# GUI
root = tk.Tk()
root.title("Expense Tracker")
root.geometry("400x500")

tk.Label(root, text="Amount").pack()
amount_entry = tk.Entry(root)
amount_entry.pack()

tk.Label(root, text="Category").pack()
category_entry = tk.Entry(root)
category_entry.pack()

tk.Button(root, text="Add Expense", command=add_expense).pack(pady=5)
tk.Button(root, text="Delete Selected", command=delete_expense).pack(pady=5)

listbox = tk.Listbox(root, width=50)
listbox.pack(pady=10)

total_label = tk.Label(root, text="Total: ₹0")
total_label.pack()

view_expenses()

root.mainloop()