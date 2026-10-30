# عديل ت حذف  – إضافة ع قواعد البيات مع عمليات( ل للربط م برنامج متكام
 
import tkinter as tk 
from tkinter import messagebox, ttk 
import pymysql 
 
 
def connect_to_db(): 
    return pymysql.connect( 
        host='localhost', 
        user='root', 
        password='', 
        database='login' 
    ) 
 
#  الطالب بيانات جلب 
def fetch_students(): 
    try: 
        conn = connect_to_db() 
        cursor = conn.cursor() 
        cursor.execute("SELECT * FROM student") 
        rows = cursor.fetchall() 
        return rows 
    except pymysql.MySQLError as err: 
        messagebox.showerror("Database Error", f"Error: {err}") 
        return [] 
    finally: 
        if 'cursor' in locals(): 
            cursor.close() 
        if 'conn' in locals(): 
            conn.close() 
 
   