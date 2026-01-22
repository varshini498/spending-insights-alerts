from flask import Flask, render_template, request, redirect
import sqlite3
from datetime import date

app = Flask(__name__)

DAILY_LIMIT = 1000
MONTHLY_LIMIT = 5000

def get_db():
    conn = sqlite3.connect('spending.db')
    conn.row_factory = sqlite3.Row
    return conn

@app.route('/')
def dashboard():
    conn = get_db()
    transactions = conn.execute(
        'SELECT * FROM transactions ORDER BY id DESC'
    ).fetchall()

    total_spent = sum([t['amount'] for t in transactions])

    today = date.today().isoformat()
    daily_total = sum(
        [t['amount'] for t in transactions if t['date'] == today]
    )

    alert = None
    if daily_total > DAILY_LIMIT:
        alert = "⚠ High spending detected today!"
    elif total_spent > MONTHLY_LIMIT:
        alert = "⚠ Monthly spending limit exceeded!"

    conn.close()
    return render_template(
        'dashboard.html',
        transactions=transactions,
        total=total_spent,
        daily=daily_total,
        alert=alert
    )

@app.route('/add', methods=['GET', 'POST'])
def add_transaction():
    if request.method == 'POST':
        amount = float(request.form['amount'])
        category = request.form['category']
        today = date.today().isoformat()

        conn = get_db()
        conn.execute(
            'INSERT INTO transactions (amount, category, date) VALUES (?, ?, ?)',
            (amount, category, today)
        )
        conn.commit()
        conn.close()

        return redirect('/')

    return render_template('add_transaction.html')

if __name__ == '__main__':
    app.run(debug=True)
