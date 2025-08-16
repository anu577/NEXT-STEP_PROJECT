from flask import Flask, render_template, request
import sqlite3

app = Flask(__name__)

# Create database connection and table
def init_db():
    conn = sqlite3.connect('nextstep.db')
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS contacts (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            email TEXT,
            message TEXT
        )
    ''')
    conn.commit()
    conn.close()

@app.route('/')
def contact_page():
    return render_template('contact.html')

@app.route('/submit', methods=['POST'])
def submit_contact():
    name = request.form['name']
    email = request.form['email']
    message = request.form['message']

    conn = sqlite3.connect('nextstep.db')
    cursor = conn.cursor()
    cursor.execute('INSERT INTO contacts (name, email, message) VALUES (?, ?, ?)',
                   (name, email, message))
    conn.commit()
    conn.close()

    return "Thank you for contacting us!"

if __name__ == '__main__':
    init_db()
    app.run(debug=True)
