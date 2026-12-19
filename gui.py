import customtkinter as ctk
import sqlite3
from traker_pro import create_database
create_database()

app = ctk.CTk(fg_color="darkgray")
app.geometry("400x550")

# 1. add categories
def add_category():
    name = cat_entry.get()
    with sqlite3.connect('tracker_pro.db') as conn:
        conn.execute("INSERT INTO categories (name) VALUES (?)", (name,))

cat_entry = ctk.CTkEntry(app, placeholder_text="Назва категорії")
cat_entry.pack(pady=10)
ctk.CTkButton(app, text="Додати категорію", command=add_category).pack(pady=5)

# 2. dell categiries
def delete_category():
    cat_id = del_entry.get()
    with sqlite3.connect('tracker_pro.db') as conn:
        conn.execute("PRAGMA foreign_keys = ON;")
        conn.execute("DELETE FROM categories WHERE id = ?", (cat_id,))

del_entry = ctk.CTkEntry(app, placeholder_text="ID для видалення")
del_entry.pack(pady=10)
ctk.CTkButton(app, text="Удалити категорію", command=delete_category).pack(pady=5)

# 3. Додавання розходів
def add_expense():
    amount = amount_entry.get()
    cat_id = exp_cat_entry.get()
    with sqlite3.connect('tracker_pro.db') as conn:
        conn.execute("PRAGMA foreign_keys = ON;")
        conn.execute("INSERT INTO expenses (amount, category_id) VALUES (?, ?)", (amount, cat_id))

amount_entry = ctk.CTkEntry(app, placeholder_text="Сумма")
amount_entry.pack(pady=10)
exp_cat_entry = ctk.CTkEntry(app, placeholder_text="ID категории")
exp_cat_entry.pack(pady=10)
ctk.CTkButton(app, text="Додати  трату", command=add_expense).pack(pady=10)

def delete_expense():
    exp_id = del_exp_entry.get()
    with sqlite3.connect('tracker_pro.db') as conn:
        conn.execute("PRAGMA foreign_keys = ON;")
        conn.execute("DELETE FROM expenses WHERE id = ?", (exp_id,))

del_exp_entry = ctk.CTkEntry(app, placeholder_text="ID трати для видалення")
del_exp_entry.pack(pady=10)
ctk.CTkButton(app, text="видалити трату по ID", command=delete_expense).pack(pady=10)

app.mainloop()

