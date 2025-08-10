import os
from PyQt6.QtWidgets import QApplication, QMainWindow, QStackedWidget
from PyQt6.QtCore import Qt, pyqtSignal
from PyQt6.QtGui import QKeyEvent

from presentation.mainMenuView.view import MainMenuView
from presentation.physicsView.view import PhysicsView
from presentation.calculatorView.view import CalculatorView
from themes.colorPalette import ColorPalette

class MainWindow(QMainWindow):
    toggle_debug_signal = pyqtSignal()

    def keyPressEvent(self, event: QKeyEvent):
        is_ctrl_alt_enter = (
            event.modifiers() == (Qt.KeyboardModifier.ControlModifier | Qt.KeyboardModifier.AltModifier) and
            event.key() in (Qt.Key.Key_Enter, Qt.Key.Key_Return)
        )
        
        if event.key() == Qt.Key.Key_F11 or is_ctrl_alt_enter:
            if self.isFullScreen():
                self.showNormal()
            else:
                self.showFullScreen()
        elif event.key() == Qt.Key.Key_F2:
            self.toggle_debug_signal.emit()
        else:
            super().keyPressEvent(event)

class AppCoordinator:
    def __init__(self):
        self.mainWindow = MainWindow()
        self.mainWindow.setWindowTitle("Tokyo Xperience")
        self.mainWindow.setGeometry(100, 100, 800, 600)
        
        self.applyTheme()

        self.stack = QStackedWidget()
        self.mainWindow.setCentralWidget(self.stack)

        self.mainMenuView = MainMenuView()
        self.physicsView = PhysicsView()
        self.calculatorView = CalculatorView()

        self.stack.addWidget(self.mainMenuView)
        self.stack.addWidget(self.physicsView)
        self.stack.addWidget(self.calculatorView)

        self.connectSignals()
        self.showMainMenu()

    def applyTheme(self):
        app = QApplication.instance()
        if not app:
            return

        qss_path = os.path.join(os.path.dirname(__file__), '..', 'themes', 'darkTheme.qss')

        with open(qss_path, 'r') as f:
            qss_content = f.read()

        for color_name, color_value in vars(ColorPalette).items():
            if not color_name.startswith('__'):
                placeholder = f"{{{{{color_name}}}}}"
                qss_content = qss_content.replace(placeholder, color_value)
        
        app.setStyleSheet(qss_content)

    def connectSignals(self):
        self.mainWindow.toggle_debug_signal.connect(self.physicsView.toggle_debug_overlay)
        self.mainMenuView.open_scene_button.clicked.connect(self.showPhysicsScene)
        self.mainMenuView.calculator_button.clicked.connect(self.showCalculatorScene)
        self.physicsView.back_clicked.connect(self.showMainMenu)
        self.calculatorView.back_button.clicked.connect(self.showMainMenu)

    def showMainMenu(self):
        self.stack.setCurrentWidget(self.mainMenuView)

    def showPhysicsScene(self):
        self.stack.setCurrentWidget(self.physicsView)

    def showCalculatorScene(self):
        self.stack.setCurrentWidget(self.calculatorView)

    def start(self):
        self.mainWindow.show()