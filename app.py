import sys
import sqlite3
from PyQt5.QtWidgets import *
from PyQt5.QtCore import *

# ================= DATABASE =================
def connect():
    return sqlite3.connect("students.db")

def create_table():
    conn = connect()
    cur = conn.cursor()
    cur.execute("""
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
    cur = conn.cursor()
    cur.execute("INSERT INTO students (email, phone) VALUES (?, ?)", (email, phone))
    conn.commit()
    conn.close()

def get_students():
    conn = connect()
    cur = conn.cursor()
    cur.execute("SELECT * FROM students")
    rows = cur.fetchall()
    conn.close()
    return rows

# ================= MAIN WINDOW =================
class App(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("تطبيق الطلاب")
        self.setGeometry(200, 100, 700, 500)
        self.setStyleSheet("background-color:#0b1320; color:white;")

        layout = QVBoxLayout()

        # عنوان
        title = QLabel("تسجيل طالب")
        title.setAlignment(Qt.AlignCenter)
        title.setStyleSheet("font-size:22px;")
        layout.addWidget(title)

        # إدخال الإيميل
        self.email = QLineEdit()
        self.email.setPlaceholderText("الإيميل")
        layout.addWidget(self.email)

        # إدخال الهاتف
        self.phone = QLineEdit()
        self.phone.setPlaceholderText("رقم الهاتف")
        layout.addWidget(self.phone)

        # زر تسجيل
        btn = QPushButton("إضافة")
        btn.clicked.connect(self.add_student)
        layout.addWidget(btn)

        # جدول
        self.table = QTableWidget()
        self.table.setColumnCount(3)
        self.table.setHorizontalHeaderLabels(["ID", "Email", "Phone"])
        layout.addWidget(self.table)

        self.setLayout(layout)

        self.load_data()

    def add_student(self):
        email = self.email.text()
        phone = self.phone.text()
        if not email or not phone:
            QMessageBox.warning(self, " تم", "أدخل البيانات")
            return

        insert_student(email, phone)

        self.email.clear()
        self.phone.clear()

        self.load_data()

    def load_data(self):
        data = get_students()
        self.table.setRowCount(0)

        for i, row in enumerate(data):
            self.table.insertRow(i)
            for j, value in enumerate(row):
                self.table.setItem(i, j, QTableWidgetItem(str(value)))

# ================= RUN =================
if __name__ == "__main__":
    create_table()

    app = QApplication(sys.argv)
    window = App()
    window.show()
    sys.exit(app.exec_()) 