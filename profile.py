from PyQt5.QtWidgets import *
from PyQt5.QtGui import *

class StudentProfile(QWidget):
    def __init__(self):
        super().__init__()

        layout = QVBoxLayout()

        self.image = QLabel()
        self.image.setFixedSize(150,150)

        self.info = QLabel("اختر طالب")

        layout.addWidget(self.image)
        layout.addWidget(self.info)

        self.setLayout(layout)

    def show_data(self, data):
        self.info.setText(f"""
الاسم: {data[1]}
الهاتف: {data[2]} 
البريد: {data[3]}
التخصص: {data[4]} 
""")

        if data[5]:
            pix = QPixmap()
            pix.loadFromData(data[5])
            self.image.setPixmap(pix.scaled(150,150)) 