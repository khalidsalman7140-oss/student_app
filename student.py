import sys
import sqlite3
from PyQt5.QtWidgets import (
    QApplication, QWidget, QLabel, QLineEdit, QPushButton,
    QVBoxLayout, QHBoxLayout, QFileDialog, QMessageBox, QTableWidget, QTableWidgetItem
)
from PyQt5.QtGui import QPixmap, QFont
from PyQt5.QtCore import Qt

class StudentWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Student Management System")
        self.setGeometry(200, 100, 800, 600)

        # قاعدة البيانات
        self.conn = sqlite3.connect("students.db")
        self.cursor = self.conn.cursor()
        self.create_students_table()

        # تصميم الواجهة
        main_layout = QVBoxLayout()
        form_layout = QHBoxLayout()

        # عمود النموذج لإضافة الطلاب
        self.name_input = QLineEdit(); self.name_input.setPlaceholderText("الاسم الكامل")
        self.phone_input = QLineEdit(); self.phone_input.setPlaceholderText("رقم الهاتف")
        self.email_input = QLineEdit(); self.email_input.setPlaceholderText("البريد الإلكتروني")
        self.address_input = QLineEdit(); self.address_input.setPlaceholderText("العنوان")
        self.major_input = QLineEdit(); self.major_input.setPlaceholderText("التخصص")
        self.college_input = QLineEdit(); self.college_input.setPlaceholderText("الكلية")
        self.photo_path = ""

        self.photo_button = QPushButton("اختر صورة")
        self.photo_button.clicked.connect(self.select_photo)

        self.add_button = QPushButton("إضافة طالب")
        self.add_button.clicked.connect(self.add_student)

        form_left = QVBoxLayout()
        form_left.addWidget(self.name_input)
        form_left.addWidget(self.phone_input)
        form_left.addWidget(self.email_input)
        form_left.addWidget(self.address_input)
        form_left.addWidget(self.major_input)
        form_left.addWidget(self.college_input)
        form_left.addWidget(self.photo_button)
        form_left.addWidget(self.add_button)

        form_layout.addLayout(form_left)

        # جدول عرض الطلاب
        self.table = QTableWidget()
        self.table.setColumnCount(8)
        self.table.setHorizontalHeaderLabels(["ID", "الاسم", "الهاتف", "البريد", "العنوان", "التخصص", "الكلية", "صورة"])
        self.load_students()

        main_layout.addLayout(form_layout)
        main_layout.addWidget(self.table)

        self.setLayout(main_layout)

    def create_students_table(self):
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS students (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT,
                phone TEXT,
                email TEXT,
                address TEXT,
                major TEXT,
                college TEXT,
                photo BLOB
            )
        """)
        self.conn.commit()

    def select_photo(self):
        path, _ = QFileDialog.getOpenFileName(self, "اختر صورة الطالب", "", "Images (*.png *.jpg *.jpeg)")
        if path:
            self.photo_path = path
            QMessageBox.information(self, "نجاح", "تم اختيار الصورة بنجاح!")

    def add_student(self):
        if not all([self.name_input.text(), self.phone_input.text(), self.email_input.text(), self.address_input.text(), self.major_input.text(), self.college_input.text(), self.photo_path]):
            QMessageBox.warning(self, "خطأ", "يجب ملء كل الحقول واختيار صورة الطالب!")
            return

        with open(self.photo_path, "rb") as f:
            photo_data = f.read()

        self.cursor.execute("""
            INSERT INTO students (name, phone, email, address, major, college, photo)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """, (self.name_input.text(), self.phone_input.text(), self.email_input.text(), self.address_input.text(), self.major_input.text(), self.college_input.text(), photo_data))
        self.conn.commit()

        QMessageBox.information(self, "نجاح", "تم إضافة الطالب بنجاح!")
        self.clear_form()
        self.load_students()

    def clear_form(self):
        self.name_input.clear()
        self.phone_input.clear()
        self.email_input.clear()
        self.address_input.clear()
        self.major_input.clear()
        self.college_input.clear()
        self.photo_path = ""

    def load_students(self):
        self.table.setRowCount(0)
        self.cursor.execute("SELECT * FROM students")
        for row_index, row_data in enumerate(self.cursor.fetchall()):
            self.table.insertRow(row_index)
            for col_index, data in enumerate(row_data[:-1]):  # باستثناء الصورة
                self.table.setItem(row_index, col_index, QTableWidgetItem(str(data)))
            self.table.setItem(row_index, 7, QTableWidgetItem("صورة موجودة" if row_data[-1] else "لا يوجد"))

    def closeEvent(self, event):
        self.conn.close()
        event.accept()


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = StudentWindow()
    window.show()
    sys.exit(app.exec_()) 