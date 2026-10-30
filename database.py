import sqlite3

# إنشاء اتصال بقاعدة البيانات
conn = sqlite3.connect("students.db")
cursor = conn.cursor()

# إنشاء جدول الطلاب
def create_table():
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS students (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        phone TEXT, 
        email TEXT,
        major TEXT,
        photo BLOB
    )
    """)  
    conn.commit() 