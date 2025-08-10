import sys
from PyQt6.QtWidgets import QApplication
from application.appCoordinator import AppCoordinator

if __name__ == '__main__':
    app = QApplication(sys.argv)
    coordinator = AppCoordinator()
    coordinator.start()
    sys.exit(app.exec())