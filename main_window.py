from PyQt5.QtWidgets import *

class MainWindow(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("التطبيق")
        self.setGeometry(300, 150, 600, 400)

        layout = QVBoxLayout()

        label = QLabel("🎉 مرحباً بك في التطبيق")
        label.setStyleSheet("font-size: 20px;")
        layout.addWidget(label)

        self.setLayout(layout) 