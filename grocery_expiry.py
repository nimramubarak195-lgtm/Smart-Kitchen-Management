
import tkinter as tk
from tkinter import ttk, messagebox
import sqlite3
from datetime import datetime, date, timedelta

# Database connection
conn = sqlite3.connect("groceries.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS groceries (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    quantity TEXT,
    purchase_date TEXT,
    expiry_date TEXT
)
""")
conn.commit()


# Add grocery item
def add_item():
    name = name_entry.get()
    quantity = quantity_entry.get()
    purchase = purchase_entry.get()
    expiry = expiry_entry.get()

    if not name or not quantity or not purchase or not expiry:
        messagebox.showwarning("Warning", "Please fill all fields")
        return

    try:
        purchase_date = datetime.strptime(purchase, "%Y-%m-%d").date()
        expiry_date = datetime.strptime(expiry, "%Y-%m-%d").date()

        if expiry_date < purchase_date:
            messagebox.showwarning(
                "Warning", "Expiry date cannot be before purchase date"
            )
            return

    except ValueError:
        messagebox.showerror(
            "Invalid Date", "Enter dates in YYYY-MM-DD format"
        )
        return

    cursor.execute("""
        INSERT INTO groceries (name, quantity, purchase_date, expiry_date)
        VALUES (?, ?, ?, ?)
    """, (name, quantity, purchase, expiry))

    conn.commit()

    messagebox.showinfo("Success", "Grocery added successfully!")

    name_entry.delete(0, tk.END)
    quantity_entry.delete(0, tk.END)
    purchase_entry.delete(0, tk.END)
    expiry_entry.delete(0, tk.END)

    view_items()


# View grocery items
def view_items():
    for row in tree.get_children():
        tree.delete(row)

    cursor.execute("SELECT * FROM groceries")
    items = cursor.fetchall()

    today = date.today()

    for item in items:
        expiry = datetime.strptime(item[4], "%Y-%m-%d").date()
        days_left = (expiry - today).days

        if days_left < 0:
            status = "EXPIRED"
        elif days_left <= 3:
            status = "EXPIRING SOON"
        else:
            status = "FRESH"

        tree.insert("", tk.END, values=(*item, status))


# Delete grocery item
def delete_item():
    selected = tree.selection()

    if not selected:
        messagebox.showwarning("Warning", "Select an item to delete")
        return

    item = tree.item(selected[0])
    item_id = item["values"][0]

    cursor.execute("DELETE FROM groceries WHERE id=?", (item_id,))
    conn.commit()

    messagebox.showinfo("Success", "Item deleted successfully!")
    view_items()


# Main window
root = tk.Tk()
root.title("Kitchen Groceries Expiry Date Management")
root.geometry("950x600")
root.configure(bg="#f0f8f0")

title = tk.Label(
    root,
    text="KITCHEN GROCERIES EXPIRY DATE MANAGEMENT",
    font=("Arial", 18, "bold"),
    bg="#f0f8f0",
    fg="darkgreen"
)
title.pack(pady=15)


# Input section
frame = tk.Frame(root, bg="#f0f8f0")
frame.pack(pady=10)

tk.Label(frame, text="Grocery Name:", bg="#f0f8f0").grid(row=0, column=0, padx=10, pady=8)
name_entry = tk.Entry(frame, width=25)
name_entry.grid(row=0, column=1)

tk.Label(frame, text="Quantity:", bg="#f0f8f0").grid(row=1, column=0, padx=10, pady=8)
quantity_entry = tk.Entry(frame, width=25)
quantity_entry.grid(row=1, column=1)

tk.Label(frame, text="Purchase Date (YYYY-MM-DD):", bg="#f0f8f0").grid(row=2, column=0, padx=10, pady=8)
purchase_entry = tk.Entry(frame, width=25)
purchase_entry.grid(row=2, column=1)

tk.Label(frame, text="Expiry Date (YYYY-MM-DD):", bg="#f0f8f0").grid(row=3, column=0, padx=10, pady=8)
expiry_entry = tk.Entry(frame, width=25)
expiry_entry.grid(row=3, column=1)


# Buttons
button_frame = tk.Frame(root, bg="#f0f8f0")
button_frame.pack(pady=10)

tk.Button(
    button_frame, text="Add Grocery",
    command=add_item, bg="green", fg="white",
    width=15
).grid(row=0, column=0, padx=10)

tk.Button(
    button_frame, text="View Groceries",
    command=view_items, bg="blue", fg="white",
    width=15
).grid(row=0, column=1, padx=10)

tk.Button(
    button_frame, text="Delete Item",
    command=delete_item, bg="red", fg="white",
    width=15
).grid(row=0, column=2, padx=10)


# Grocery table
columns = ("ID", "Name", "Quantity", "Purchase Date", "Expiry Date", "Status")

tree = ttk.Treeview(root, columns=columns, show="headings")

for col in columns:
    tree.heading(col, text=col)
    tree.column(col, width=140, anchor="center")

tree.pack(pady=20, fill="both", expand=True)

# Status colors
tree.tag_configure("expired", foreground="red")

view_items()

root.mainloop()
