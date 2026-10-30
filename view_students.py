from PyQt5.QtWidgets import *
from db import get_students

class ViewStudents(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("عرض الطلاب")
        self.setGeometry(200, 100, 600, 400)

        layout = QVBoxLayout()

        self.table = QTableWidget()
        self.table.setColumnCount(3)
        self.table.setHorizontalHeaderLabels(["ID", "Email", "Phone"])

        layout.addWidget(self.table)
        self.setLayout(layout)

        self.load_data()

    def load_data(self):
        students = get_students()
        self.table.setRowCount(0)

        for row_index, row in enumerate(students):
            self.table.insertRow(row_index)
            for col_index, value in enumerate(row):
                self.table.setItem(row_index, col_index, QTableWidgetItem(str(value))) 