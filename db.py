import sqlite3

def connect():
    conn = sqlite3.connect("students.db")
    return conn

def create_table():
    conn = connect()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS students (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        email TEXT,
        phone TEXT
    )
    """)

    conn.commit()
    conn.close()

def insert_student(email, phone):
    conn = connect()
    cursor = conn.cursor()

    cursor.execute("INSERT INTO students (email, phone) VALUES (?, ?)", (email, phone))

    conn.commit()
    conn.close()

def get_students():
    conn = connect()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM students")
    rows = cursor.fetchall()

    conn.close()
    return rows 