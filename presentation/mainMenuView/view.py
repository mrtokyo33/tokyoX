from PyQt6.QtWidgets import QWidget, QLabel, QPushButton, QVBoxLayout
from PyQt6.QtCore import Qt
import qtawesome as qta

class MainMenuView(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)

        layout = QVBoxLayout(self)
        layout.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.setSpacing(20)

        self.title_label = QLabel("TokyoX")
        self.title_label.setStyleSheet("font-size: 40px; font-weight: bold;")
        self.title_label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.open_scene_button = QPushButton()
        self.open_scene_button.setIcon(qta.icon('fa5s.folder-open', color='white'))
        self.open_scene_button.setText("Open Scene")
        self.open_scene_button.setMinimumHeight(40)
        self.open_scene_button.setStyleSheet("""
            QPushButton {
                background-color: #9b59b6;
                border: 1px solid #9b59b6;
                color: white;
                border-radius: 6px;
                padding: 8px 16px;
                font-weight: bold;
                font-size: 14px;
            }
            QPushButton:hover {
                background-color: #af7ac5;
                border-color: #af7ac5;
            }
            QPushButton:pressed {
                background-color: #884ea0;
                border-color: #884ea0;
            }
        """)

        self.calculator_button = QPushButton()
        self.calculator_button.setIcon(qta.icon('fa5s.calculator', color='white'))
        self.calculator_button.setText("Calculator")
        self.calculator_button.setMinimumHeight(40)
        self.calculator_button.setStyleSheet("""
            QPushButton {
                background-color: #9b59b6;
                border: 1px solid #9b59b6;
                color: white;
                border-radius: 6px;
                padding: 8px 16px;
                font-weight: bold;
                font-size: 14px;
            }
            QPushButton:hover {
                background-color: #af7ac5;
                border-color: #af7ac5;
            }
            QPushButton:pressed {
                background-color: #884ea0;
                border-color: #884ea0;
            }
        """)

        layout.addWidget(self.title_label)
        layout.addWidget(self.open_scene_button)
        layout.addWidget(self.calculator_button)