from fastapi import FastAPI
import sqlite3
from traker_pro import create_database

create_database()
app = FastAPI()

@app.get("/categories")
def get_categories():
    with sqlite3.connect('tracker_pro.db') as conn:
        select_id = conn.execute("SELECT id, name FROM categories")
        return {"categories": select_id.fetchall()}

@app.get("/expenses")
def get_expenses():
    with sqlite3.connect('tracker_pro.db') as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT expenses.id, expenses.amount, categories.name FROM expenses JOIN categories ON expenses.category_id = categories.id")
        return {"expenses": cursor.fetchall()}

