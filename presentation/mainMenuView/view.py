from PyQt6.QtWidgets import QWidget, QLabel, QPushButton, QVBoxLayout
from PyQt6.QtCore import Qt

class MainMenuView(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)

        layout = QVBoxLayout(self)
        layout.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.setSpacing(20)

        self.title_label = QLabel("TokyoX")
        self.title_label.setStyleSheet("font-size: 40px; font-weight: bold;")
        self.title_label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.open_scene_button = QPushButton("Open Scene")
        self.open_scene_button.setMinimumHeight(40)

        self.calculator_button = QPushButton("Calculator")
        self.calculator_button.setMinimumHeight(40)

        layout.addWidget(self.title_label)
        layout.addWidget(self.open_scene_button)
        layout.addWidget(self.calculator_button)