from PyQt5.QtWidgets import *
from database import cursor, conn

class AddStudent(QWidget):
    def __init__(self):
        super().__init__()

        layout = QVBoxLayout()

        self.name = QLineEdit()
        self.name.setPlaceholderText("الاسم")

        self.phone = QLineEdit()
        self.phone.setPlaceholderText("الهاتف")

        self.email = QLineEdit()
        self.email.setPlaceholderText("البريد")

        self.major = QLineEdit()
        self.major.setPlaceholderText("التخصص")

        self.photo_path = ""

        self.btn_photo = QPushButton("اختيار صورة")
        self.btn_photo.clicked.connect(self.select_photo)

        self.btn_save = QPushButton("حفظ")
        self.btn_save.clicked.connect(self.save)

        layout.addWidget(self.name)
        layout.addWidget(self.phone)
        layout.addWidget(self.email)
        layout.addWidget(self.major)
        layout.addWidget(self.btn_photo)
        layout.addWidget(self.btn_save)

        self.setLayout(layout)

    def select_photo(self):
        path, _ = QFileDialog.getOpenFileName(self, "Image", "", "Images (*.png *.jpg)")
        if path:
            self.photo_path = path

    def save(self):
        photo = None
        if self.photo_path:
            with open(self.photo_path, "rb") as f:
                photo = f.read()

        cursor.execute("""
        INSERT INTO students (name, phone, email, major, photo)
        VALUES (?, ?, ?, ?, ?)
        """, (self.name.text(), self.phone.text(), self.email.text(), self.major.text(), photo))
        conn.commit()

        QMessageBox.information(self, "تم", "تم الحفظ") 