from PyQt6.QtWidgets import QWidget, QLabel, QPushButton, QVBoxLayout, QHBoxLayout
from PyQt6.QtCore import Qt, pyqtSignal
from themes.colorPalette import ColorPalette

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
        back_button = QPushButton("←")
        back_button.setObjectName("BackButton")
        
        minimize_button = QPushButton("−")
        minimize_button.setObjectName("SidebarControlButton")

        header_layout.addWidget(back_button)
        header_layout.addStretch()
        header_layout.addWidget(minimize_button)

        sidebar_title = QLabel("Physics Options")
        add_particle_button = QPushButton("Add Particle")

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