from flask import Flask, render_template, request, redirect
import sqlite3
from datetime import datetime

app = Flask(__name__)

def get_db():
    conn = sqlite3.connect("invoice.db")
    conn.execute("""
        CREATE TABLE IF NOT EXISTS invoices (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            customer TEXT,
            amount TEXT,
            date TEXT
        )
    """)
    return conn

@app.route("/")
def home():
    db = get_db()
    invoices = db.execute("SELECT * FROM invoices").fetchall()
    return render_template("index.html", invoices=invoices)

@app.route("/add", methods=["POST"])
def add_invoice():
    customer = request.form["customer"]
    amount = request.form["amount"]
    date = datetime.now().strftime("%Y-%m-%d")

    db = get_db()
    db.execute(
        "INSERT INTO invoices (customer, amount, date) VALUES (?, ?, ?)",
        (customer, amount, date)
    )
    db.commit()
    return redirect("/")

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=5000)