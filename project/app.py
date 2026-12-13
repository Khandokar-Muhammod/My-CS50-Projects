from flask import Flask, render_template, request, redirect, url_for, session, jsonify
import sqlite3
from datetime import datetime

app = Flask(__name__)
app.secret_key = 'your_secret_key'

# Database setup
def init_db():
    conn = sqlite3.connect('expenses.db')
    c = conn.cursor()
    c.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL
        )
    ''')
    c.execute('''
        CREATE TABLE IF NOT EXISTS expenses (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER,
            amount REAL,
            category TEXT,
            date TEXT,
            FOREIGN KEY(user_id) REFERENCES users(id)
        )
    ''')
    conn.commit()
    conn.close()

init_db()

# User registration
@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        conn = sqlite3.connect('expenses.db')
        c = conn.cursor()
        try:
            c.execute('INSERT INTO users (username, password) VALUES (?, ?)', (username, password))
            conn.commit()
        except sqlite3.IntegrityError:
            return 'Username already exists!'
        conn.close()
        return redirect(url_for('login'))
    return render_template('register.html')

# User login
@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        conn = sqlite3.connect('expenses.db')
        c = conn.cursor()
        c.execute('SELECT id FROM users WHERE username = ? AND password = ?', (username, password))
        user = c.fetchone()
        conn.close()
        if user:
            session['user_id'] = user[0]
            session['username'] = username
            return redirect(url_for('index'))
        else:
            return 'Invalid credentials!'
    return render_template('login.html')

# Logout
@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('login'))

# Main page
@app.route('/')
def index():
    if 'user_id' not in session:
        return redirect(url_for('login'))
    return render_template('index.html')

# Add expense
@app.route('/add_expense', methods=['POST'])
def add_expense():
    if 'user_id' not in session:
        return jsonify({'status': 'error', 'message': 'Not logged in'})
    amount = float(request.form['amount'])
    category = request.form['category']
    date = request.form['date']
    conn = sqlite3.connect('expenses.db')
    c = conn.cursor()
    c.execute('INSERT INTO expenses (user_id, amount, category, date) VALUES (?, ?, ?, ?)',
              (session['user_id'], amount, category, date))
    conn.commit()
    conn.close()
    return jsonify({'status': 'success'})

# Get expenses (for table and chart)
@app.route('/get_expenses')
def get_expenses():
    if 'user_id' not in session:
        return jsonify([])
    conn = sqlite3.connect('expenses.db')
    c = conn.cursor()
    c.execute('SELECT amount, category, date FROM expenses WHERE user_id = ?', (session['user_id'],))
    expenses = c.fetchall()
    conn.close()
    expenses_list = [{'amount': e[0], 'category': e[1], 'date': e[2]} for e in expenses]
    return jsonify(expenses_list)

# Get weekly spending data for chart
@app.route('/weekly_spending')
def weekly_spending():
    if 'user_id' not in session:
        return jsonify([])
    conn = sqlite3.connect('expenses.db')
    c = conn.cursor()
    c.execute('''
        SELECT strftime('%Y-%W', date) as week, SUM(amount)
        FROM expenses WHERE user_id = ?
        GROUP BY week
        ORDER BY week
    ''', (session['user_id'],))
    data = c.fetchall()
    # Format data
    weeks = [row[0] for row in data]
    sums = [row[1] for row in data]
    conn.close()
    return jsonify({'weeks': weeks, 'sums': sums})

if __name__ == '__main__':
    app.run(debug=True)
