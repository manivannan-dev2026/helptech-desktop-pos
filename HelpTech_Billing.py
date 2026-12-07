import tkinter as tk
from tkinter import messagebox, ttk
import sqlite3
from datetime import datetime

# 1. SQLite Database உருவாக்குதல் (நிரந்தர Offline சேமிப்பு)
conn = sqlite3.connect("helptech_sales.db")
cursor = conn.cursor()
cursor.execute("""
    CREATE TABLE IF NOT EXISTS bills (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        date TEXT,
        customer TEXT,
        item TEXT,
        qty INTEGER,
        price REAL,
        total REAL
    )
""")
conn.commit()

# 2. பில் கணக்கிட்டு SQLite-ல் சேமிக்கும் Function
def save_bill():
    cust = entry_cust.get().strip() or "Walk-in Customer"
    item = entry_item.get().strip()
    qty_txt = entry_qty.get().strip()
    price_txt = entry_price.get().strip()

    if not item or not qty_txt or not price_txt:
        messagebox.showwarning("Warning", "Enter Item, Quantity, and Price!")
        return

    try:
        qty = int(qty_txt)
        price = float(price_txt)
        total = round(qty * price, 2)
        now = datetime.now().strftime("%d-%m-%Y %I:%M %p")

        cursor.execute(
            "INSERT INTO bills (date, customer, item, qty, price, total) VALUES (?, ?, ?, ?, ?, ?)",
            (now, cust, item, qty, price, total)
        )
        conn.commit()

        messagebox.showinfo("Success!", f"Bill Saved!\nTotal Amount: Rs. {total}")
        entry_item.delete(0, tk.END)
        entry_qty.delete(0, tk.END)
        entry_price.delete(0, tk.END)
        load_bills()
    except ValueError:
        messagebox.showerror("Error", "Quantity and Price must be numbers!")

# 3. பழைய பில்களைத் திரையில் காட்டும் Function
def load_bills():
    for row in tree.get_children():
        tree.delete(row)
    cursor.execute("SELECT id, date, customer, item, qty, total FROM bills ORDER BY id DESC")
    for row in cursor.fetchall():
        tree.insert("", tk.END, values=row)

# 4. Windows App திரை வடிவமைப்பு (Frontend UI)
root = tk.Tk()
root.title("HelpTech Systems — Offline POS Billing Software")
root.geometry("780x540")
root.configure(bg="#F4F7FC")

header = tk.Label(root, text="HelpTech Systems — Smart POS Billing", font=("Arial", 16, "bold"), bg="#0F172A", fg="white", pady=12)
header.pack(fill=tk.X)

frame_form = tk.Frame(root, bg="#F4F7FC", pady=15)
frame_form.pack()

tk.Label(frame_form, text="Customer Name:", bg="#F4F7FC", font=("Arial", 10, "bold")).grid(row=0, column=0, padx=5, pady=5)
entry_cust = tk.Entry(frame_form, width=22, font=("Arial", 10))
entry_cust.grid(row=0, column=1, padx=5, pady=5)

tk.Label(frame_form, text="Item Name:", bg="#F4F7FC", font=("Arial", 10, "bold")).grid(row=0, column=2, padx=5, pady=5)
entry_item = tk.Entry(frame_form, width=22, font=("Arial", 10))
entry_item.grid(row=0, column=3, padx=5, pady=5)

tk.Label(frame_form, text="Quantity (Qty):", bg="#F4F7FC", font=("Arial", 10, "bold")).grid(row=1, column=0, padx=5, pady=5)
entry_qty = tk.Entry(frame_form, width=22, font=("Arial", 10))
entry_qty.grid(row=1, column=1, padx=5, pady=5)

tk.Label(frame_form, text="Price (Rs):", bg="#F4F7FC", font=("Arial", 10, "bold")).grid(row=1, column=2, padx=5, pady=5)
entry_price = tk.Entry(frame_form, width=22, font=("Arial", 10))
entry_price.grid(row=1, column=3, padx=5, pady=5)

btn_save = tk.Button(root, text="SAVE BILL TO DATABASE", command=save_bill, bg="#FF6B00", fg="white", font=("Arial", 11, "bold"), padx=20, pady=6)
btn_save.pack(pady=5)

cols = ("ID", "Date", "Customer", "Item", "Qty", "Total (Rs)")
tree = ttk.Treeview(root, columns=cols, show="headings", height=12)
for col in cols:
    tree.heading(col, text=col)
    tree.column(col, width=120, anchor=tk.CENTER)
tree.pack(padx=15, pady=10, fill=tk.BOTH, expand=True)

footer = tk.Label(root, text="© 2026 HelpTech Systems | Offline SQLite Database Enabled", bg="#E2E8F0", fg="#334155", pady=5)
footer.pack(fill=tk.X)

load_bills()
root.mainloop()
