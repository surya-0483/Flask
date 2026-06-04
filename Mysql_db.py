# DATABASE CONNECTION & USER DATA STORAGE:
# =============================================
# THIS DATABSE IS USED TO STORE THE FOLLOWING THINGS
# USER DETAILS,NOTES AND UPLOADED FILES AND AUTHENTICATION DATA
#USING MYSQL.CONNECTOR 
#======================
# THIS IS USED TO CONNECT PYTHON WITH MYSQL DATABASE
# IMPORT MYSQL.CONNECTOR
'''
from flask import Flask, request
import mysql.connector

app = Flask(__name__)

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="root",
    database="flaskdb"
)


@app.route('/')
def home():
    return """
    <h1>User Registration Form</h1>

    <form action="/register" method="POST">
        <label>Username:</label><br>
        <input type="text" name="username" required><br><br>

        <label>Email:</label><br>
        <input type="email" name="email" required><br><br>

        <label>Password:</label><br>
        <input type="password" name="password" required><br><br>

        <button type="submit">Register</button>
    </form>
    """


@app.route('/register', methods=['POST'])
def register():
    cursor = conn.cursor()

    username = request.form['username']
    email = request.form['email']
    password = request.form['password']

    query = """
    INSERT INTO users(username, email, password)
    VALUES(%s, %s, %s)
    """

    cursor.execute(query, (username, email, password))
    conn.commit()
    cursor.close()

    return """
    <h2>User Registered Successfully ✅</h2>
    <a href="/">Go Back</a>
    """

if __name__ == "__main__":
    app.run(debug=True)
'''
'''
import sqlite3

# Connect to database
conn = sqlite3.connect("flaskdb.db")

# Create cursor object
cursor = conn.cursor()

# Create users table
cursor.execute("""
CREATE TABLE IF NOT EXISTS user(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username VARCHAR(100),
    email VARCHAR(100),
    password VARCHAR(255),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
)
""")

# Create notes table
cursor.execute("""
CREATE TABLE IF NOT EXISTS notes(
    note_id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER,
    title VARCHAR(200),
    content TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
)
""")

# Create uploads table
cursor.execute("""
CREATE TABLE IF NOT EXISTS uploads(
    file_id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER,
    filename VARCHAR(255),
    filepath VARCHAR(255),
    uploaded_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
)
""")

# Save changes
conn.commit()

print("Tables Created Successfully")

# Close connection
conn.close()
'''
