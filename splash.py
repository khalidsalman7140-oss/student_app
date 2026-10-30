from PyQt5.QtWidgets import *
from PyQt5.QtGui import *
from PyQt5.QtCore import *
import sys
import random
import os


def resource_path(path):
    if hasattr(sys, "_MEIPASS"):
        return os.path.join(sys._MEIPASS, path)
    return os.path.join(os.path.abspath("."), path)


class SplashScreen(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Welcome")
        self.setGeometry(200, 100, 900, 500)
        self.setWindowFlags(Qt.FramelessWindowHint)

        # 🌌 خلفية احترافية متدرجة
        self.setStyleSheet("""
            QWidget {
                background: qlineargradient(
                    x1:0, y1:0, x2:1, y2:1,
                    stop:0 #141e30,
                    stop:1 #243b55
                );
            }
        """)

        # ================= الصورة =================
        self.image_label = QLabel(self)

        pix = QPixmap(resource_path("assets/profile.png"))

        if pix.isNull():
            print("❌ الصورة غير موجودة")
        else:
            self.image_label.setPixmap(
                pix.scaled(220, 220, Qt.KeepAspectRatio, Qt.SmoothTransformation)
            )

        self.image_label.setGeometry(340, 80, 220, 220)

        # ================= النص الرئيسي =================
        self.title = QLabel("✦ مرحباً بك أيها الطالب في موطنك الأصل ✦", self)
        self.title.setGeometry(150, 320, 600, 40)
        self.title.setAlignment(Qt.AlignCenter)

        self.title.setStyleSheet("""
            color: #00ffff;
            font-size: 22px;
            font-weight: bold;
        """)

        # ================= معلومات =================
        self.info = QLabel("✦ خالد سلمان ✦\n📞 967783701365\n📧 khalidsalman7140@gmail.com", self)
        self.info.setGeometry(250, 360, 400, 80)
        self.info.setAlignment(Qt.AlignCenter)

        self.info.setStyleSheet("""
            color: white;
            font-size: 16px;
        """)

        # ================= حركة الصورة =================
        self.anim_img = QPropertyAnimation(self.image_label, b"pos")
        self.anim_img.setDuration(3000)
        self.anim_img.setStartValue(QPoint(250, 80))
        self.anim_img.setEndValue(QPoint(450, 80))
        self.anim_img.setLoopCount(-1)
        self.anim_img.setEasingCurve(QEasingCurve.InOutQuad)
        self.anim_img.start()

        # ================= حركة النص (يمين ↔ يسار) =================
        self.anim_text = QPropertyAnimation(self.title, b"pos")
        self.anim_text.setDuration(2500)
        self.anim_text.setStartValue(QPoint(100, 320))
        self.anim_text.setEndValue(QPoint(250, 320))
        self.anim_text.setLoopCount(-1)
        self.anim_text.setEasingCurve(QEasingCurve.InOutBounce)
        self.anim_text.start()

        # ================= حركة النص (فوق ↓ تحت) =================
        self.anim_text2 = QPropertyAnimation(self.title, b"geometry")
        self.anim_text2.setDuration(2500)
        self.anim_text2.setStartValue(QRect(150, 300, 600, 40))
        self.anim_text2.setEndValue(QRect(150, 340, 600, 40))
        self.anim_text2.setLoopCount(-1)
        self.anim_text2.setEasingCurve(QEasingCurve.InOutQuad)
        self.anim_text2.start()

        # ================= تغيير ألوان النص =================
        self.timer_color = QTimer()
        self.timer_color.timeout.connect(self.change_text_color)
        self.timer_color.start(500)

        # ================= نجوم متحركة =================
        self.particles = []
        self.timer_particles = QTimer()
        self.timer_particles.timeout.connect(self.generate_stars)
        self.timer_particles.start(70)

        # ================= انتقال =================
        QTimer.singleShot(7000, self.open_main)

    # تغيير لون النص
    def change_text_color(self):
        colors = ["#00ffff", "#ffcc00", "#ff66cc", "#ffffff"]
        color = random.choice(colors)
        self.title.setStyleSheet(f"color:{color}; font-size:22px; font-weight:bold;")

    # النجوم
    def generate_stars(self):
        label = QLabel(self)
        label.setText("✦")
        label.setStyleSheet("color:white; font-size:10px;")

        x = random.randint(0, self.width())
        label.move(x, 0)
        label.show()

        self.particles.append(label)

        for p in self.particles:
            p.move(p.x(), p.y() + 3)
            if p.y() > self.height():
                p.deleteLater()

        self.particles = [p for p in self.particles if p.y() <= self.height()]

    # الانتقال
    def open_main(self):
        from main_window import MainWindow
        self.main = MainWindow()
        self.main.show()
        self.close()


if __name__ == "__main__":
    app = QApplication(sys.argv)
    splash = SplashScreen()
    splash.show()
    sys.exit(app.exec_())  










    