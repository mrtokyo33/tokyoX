from PyQt6.QtWidgets import QWidget, QLabel, QPushButton, QVBoxLayout, QHBoxLayout
from PyQt6.QtCore import Qt
import qtawesome as qta

class CalculatorView(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)

        main_layout = QHBoxLayout(self)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)

        sidebar_widget = QWidget()
        sidebar_widget.setObjectName("Sidebar")
        sidebar_widget.setFixedWidth(220)
        sidebar_widget.setStyleSheet("""
            #Sidebar {
                background-color: #2d2d2d;
            }
        """)

        sidebar_layout = QVBoxLayout(sidebar_widget)
        sidebar_layout.setAlignment(Qt.AlignmentFlag.AlignTop)
        sidebar_layout.setContentsMargins(10, 10, 10, 10)
        sidebar_layout.setSpacing(15)

        self.back_button = QPushButton()
        self.back_button.setIcon(qta.icon('fa5s.arrow-left', color='#9b59b6'))
        self.back_button.setObjectName("BackButton")
        self.back_button.setStyleSheet("""
            QPushButton {
                background-color: transparent;
                border: none;
                min-width: 20px;
                max-width: 20px;
                min-height: 20px;
                max-height: 20px;
            }
            QPushButton:hover {
                background-color: rgba(155, 89, 182, 0.2);
                border-radius: 3px;
            }
        """)

        sidebar_title = QLabel("Calculator Options")

        sidebar_layout.addWidget(self.back_button)
        sidebar_layout.addWidget(sidebar_title)

        content_area = QWidget()
        content_layout = QVBoxLayout(content_area)
        content_layout.setAlignment(Qt.AlignmentFlag.AlignCenter)
        main_label = QLabel("Calculator Area")
        content_layout.addWidget(main_label)

        main_layout.addWidget(sidebar_widget)
        main_layout.addWidget(content_area)