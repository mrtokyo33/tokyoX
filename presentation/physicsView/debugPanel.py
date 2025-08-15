from PyQt6.QtWidgets import QWidget, QLabel, QPushButton, QVBoxLayout, QHBoxLayout
from PyQt6.QtCore import Qt, pyqtSlot
from themes.colorPalette import ColorPalette
import qtawesome as qta

class DebugPanel(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.is_visible = False
        self.full_width = 220

        self.setObjectName("Sidebar")
        self.setStyleSheet(f"""
            #Sidebar {{
                background-color: {ColorPalette.BACKGROUND_TERTIARY};
            }}
        """)
        self.setFixedWidth(self.full_width)

        main_layout = QVBoxLayout(self)
        main_layout.setAlignment(Qt.AlignmentFlag.AlignTop)
        main_layout.setContentsMargins(10, 10, 10, 10)
        main_layout.setSpacing(10)

        header_layout = QHBoxLayout()
        title = QLabel("Debug Info")
        title.setStyleSheet(f"font-weight: bold; color: {ColorPalette.TEXT_ACCENT}; font-size: 14px;")
        self.minimize_button = QPushButton()
        self.minimize_button.setIcon(qta.icon('fa5s.minus', color='#9b59b6'))
        self.minimize_button.setObjectName("SidebarControlButton")
        self.minimize_button.setStyleSheet(f"""
            QPushButton {{
                background-color: transparent;
                border: none;
                min-width: 20px;
                max-width: 20px;
                min-height: 20px;
                max-height: 20px;
            }}
            QPushButton:hover {{
                background-color: rgba(155, 89, 182, 0.2);
                border-radius: 3px;
            }}
        """)
        header_layout.addWidget(title)
        header_layout.addStretch()
        header_layout.addWidget(self.minimize_button)

        self.particle_count_label = QLabel("Particles: 0")
        self.contacts_label = QLabel("Contacts: 0")
        self.energy_label = QLabel("Energy: 0 J")
        self.fps_label = QLabel("FPS: 0.00")
        


        main_layout.addLayout(header_layout)
        main_layout.addWidget(self.particle_count_label)
        main_layout.addWidget(self.contacts_label)
        main_layout.addWidget(self.energy_label)
        main_layout.addWidget(self.fps_label)
        main_layout.addStretch()
        
        # Apply styling to info labels
        label_style = f"color: {ColorPalette.TEXT_PRIMARY}; font-size: 12px; padding: 2px;"
        self.particle_count_label.setStyleSheet(label_style)
        self.contacts_label.setStyleSheet(label_style)
        self.energy_label.setStyleSheet(label_style)
        self.fps_label.setStyleSheet(label_style)

        self.minimize_button.clicked.connect(self.toggle)
        self.hide()

    @pyqtSlot(dict)
    def update_info(self, info):
        self.particle_count_label.setText(f"Particles: {info.get('count', 0)}")
        self.contacts_label.setText(f"Contacts: {info.get('contacts', 0)}")
        self.energy_label.setText(f"Energy: {info.get('energy', '0 J')}")
        self.fps_label.setText(f"FPS: {info.get('fps', 0):.2f}")

    def toggle(self):
        self.is_visible = not self.is_visible
        self.setVisible(self.is_visible)