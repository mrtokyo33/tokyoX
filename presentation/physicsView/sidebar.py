from PyQt6.QtWidgets import QWidget, QLabel, QPushButton, QVBoxLayout, QHBoxLayout
from PyQt6.QtCore import Qt, pyqtSignal
from themes.colorPalette import ColorPalette
import qtawesome as qta

class Sidebar(QWidget):
    back_clicked = pyqtSignal()
    add_particle_clicked = pyqtSignal()
    visibility_changed = pyqtSignal(bool)

    def __init__(self, parent=None):
        super().__init__(parent)
        self.is_visible = True
        self.full_width = 220

        self.setObjectName("Sidebar")
        self.setStyleSheet(f"#Sidebar {{ background-color: {ColorPalette.BACKGROUND_TERTIARY}; }}")
        
        self.main_layout = QVBoxLayout(self)
        self.main_layout.setAlignment(Qt.AlignmentFlag.AlignTop)
        self.main_layout.setContentsMargins(10, 10, 10, 10)
        self.main_layout.setSpacing(15)

        header_layout = QHBoxLayout()
        back_button = QPushButton()
        back_button.setIcon(qta.icon('fa5s.arrow-left', color='#9b59b6'))
        back_button.setObjectName("BackButton")
        back_button.setStyleSheet("""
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
        
        minimize_button = QPushButton()
        minimize_button.setIcon(qta.icon('fa5s.minus', color='#9b59b6'))
        minimize_button.setObjectName("SidebarControlButton")
        minimize_button.setStyleSheet("""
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

        header_layout.addWidget(back_button)
        header_layout.addStretch()
        header_layout.addWidget(minimize_button)

        sidebar_title = QLabel("Physics Options")
        add_particle_button = QPushButton("Add Particle")
        add_particle_button.setStyleSheet("""
            QPushButton {
                background-color: #9b59b6;
                border: 1px solid #9b59b6;
                color: white;
                border-radius: 6px;
                padding: 8px 16px;
                font-weight: bold;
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

        self.main_layout.addLayout(header_layout)
        self.main_layout.addWidget(sidebar_title)
        self.main_layout.addWidget(add_particle_button)
        self.main_layout.addStretch()

        back_button.clicked.connect(self.back_clicked.emit)
        add_particle_button.clicked.connect(self.add_particle_clicked.emit)
        minimize_button.clicked.connect(self.toggle)

    def toggle(self):
        if self.is_visible:
            self.hide()
            self.is_visible = False
        else:
            self.show()
            self.is_visible = True
        
        self.visibility_changed.emit(self.is_visible)