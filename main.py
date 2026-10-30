import sys
from PyQt5.QtWidgets import QApplication
from splash import SplashScreen

if __name__ == "__main__":
    app = QApplication(sys.argv)

    # يفتح مباشرة شاشة البداية
    window = SplashScreen()
    window.show()

    sys.exit(app.exec_()) 