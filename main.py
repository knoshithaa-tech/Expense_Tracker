import tkinter as tk
from tkinter import ttk, messagebox
import csv
import os
from datetime import datetime

FILE_NAME = "expenses.csv"

# Create CSV file if not exists
if not os.path.exists(FILE_NAME):
    with open(FILE_NAME, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["Date", "Category", "Amount", "Description"])


def add_expense():
    date = date_entry.get()
    category = category_var.get()
    amount = amount_entry.get()
    description = desc_entry.get()

    if not category or not amount:
        messagebox.showerror("Error", "Please fill all required fields")
        return

    with open(FILE_NAME, "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([date, category, amount, description])

    load_data()
    clear_fields()
    update_total()


def load_data():
    for item in tree.get_children():
        tree.delete(item)

    with open(FILE_NAME, "r") as file:
        reader = csv.reader(file)
        next(reader)

        for row in reader:
            tree.insert("", tk.END, values=row)


def clear_fields():
    category_var.set("")
    amount_entry.delete(0, tk.END)
    desc_entry.delete(0, tk.END)


def delete_expense():
    selected = tree.selection()

    if not selected:
        messagebox.showwarning("Warning", "Select a row")
        return

    values_to_delete = tree.item(selected[0])["values"]

    rows = []

    with open(FILE_NAME, "r") as file:
        reader = csv.reader(file)
        rows = list(reader)

    with open(FILE_NAME, "w", newline="") as file:
        writer = csv.writer(file)

        for row in rows:
            if row != [str(x) for x in values_to_delete]:
                writer.writerow(row)

    load_data()
    update_total()


def update_total():
    total = 0

    with open(FILE_NAME, "r") as file:
        reader = csv.DictReader(file)

        for row in reader:
            try:
                total += float(row["Amount"])
            except:
                pass

    total_label.config(text=f"Total Expense: ₹{total:.2f}")


root = tk.Tk()
root.title("Expense Tracker")
root.geometry("950x650")
root.configure(bg="#E8F6F3")

# Heading
title = tk.Label(
    root,
    text="💰 Expense Tracker",
    font=("Arial", 24, "bold"),
    bg="#1ABC9C",
    fg="white",
    pady=10
)
title.pack(fill="x")

# Form Frame
form_frame = tk.Frame(root, bg="white", bd=2, relief="ridge")
form_frame.pack(pady=15, padx=20, fill="x")

tk.Label(form_frame, text="Date", bg="white",
         font=("Arial", 11)).grid(row=0, column=0, padx=10, pady=10)

date_entry = tk.Entry(form_frame)
date_entry.grid(row=0, column=1)
date_entry.insert(0, datetime.now().strftime("%Y-%m-%d"))

tk.Label(form_frame, text="Category", bg="white",
         font=("Arial", 11)).grid(row=0, column=2)

category_var = tk.StringVar()

category_box = ttk.Combobox(
    form_frame,
    textvariable=category_var,
    values=[
        "Food",
        "Travel",
        "Shopping",
        "Bills",
        "Entertainment",
        "Other"
    ]
)
category_box.grid(row=0, column=3)

tk.Label(form_frame, text="Amount", bg="white",
         font=("Arial", 11)).grid(row=1, column=0)

amount_entry = tk.Entry(form_frame)
amount_entry.grid(row=1, column=1)

tk.Label(form_frame, text="Description", bg="white",
         font=("Arial", 11)).grid(row=1, column=2)

desc_entry = tk.Entry(form_frame, width=30)
desc_entry.grid(row=1, column=3)

# Buttons
btn_frame = tk.Frame(root, bg="#E8F6F3")
btn_frame.pack()

add_btn = tk.Button(
    btn_frame,
    text="➕ Add Expense",
    bg="#27AE60",
    fg="white",
    font=("Arial", 11, "bold"),
    command=add_expense
)
add_btn.grid(row=0, column=0, padx=10)

delete_btn = tk.Button(
    btn_frame,
    text="🗑 Delete",
    bg="#E74C3C",
    fg="white",
    font=("Arial", 11, "bold"),
    command=delete_expense
)
delete_btn.grid(row=0, column=1, padx=10)

# Total Label
total_label = tk.Label(
    root,
    text="Total Expense: ₹0",
    bg="#3498DB",
    fg="white",
    font=("Arial", 14, "bold"),
    pady=10
)
total_label.pack(fill="x", padx=20, pady=10)

# Table
columns = ("Date", "Category", "Amount", "Description")

tree = ttk.Treeview(root, columns=columns, show="headings")

for col in columns:
    tree.heading(col, text=col)
    tree.column(col, width=200)

tree.pack(fill="both", expand=True, padx=20, pady=15)

load_data()
update_total()

root.mainloop()