from PyQt6.QtWidgets import QWidget, QVBoxLayout, QFormLayout, QDoubleSpinBox, QPushButton, QLabel, QHBoxLayout
from PyQt6.QtGui import QColor
from PyQt6.QtWidgets import QColorDialog
from PyQt6.QtCore import pyqtSignal
import qtawesome as qta

class PropertiesPanel(QWidget):
    radius_changed = pyqtSignal(float)
    mass_changed = pyqtSignal(float)
    color_changed = pyqtSignal(QColor)
    preset_applied = pyqtSignal(dict)

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setObjectName("Sidebar")
        self.setFixedWidth(220)
        self.setStyleSheet("""
            #Sidebar {
                background-color: #2d2d2d;
            }
        """)
        
        self.current_color = QColor("#000000")

        main_layout = QVBoxLayout(self)
        form_layout = QFormLayout()
        form_layout.setContentsMargins(10, 10, 10, 10)
        
        title = QLabel("Properties")
        title.setStyleSheet("font-weight: bold;")

        self.radius_spinbox = QDoubleSpinBox()
        self.radius_spinbox.setRange(1.0, 100.0)
        self.radius_spinbox.setSuffix(" px")

        self.mass_spinbox = QDoubleSpinBox()
        self.mass_spinbox.setRange(0.1, 1000.0)
        self.mass_spinbox.setSuffix(" kg")

        self.color_button = QPushButton()
        self.color_button.setFixedSize(100, 25)
        
        form_layout.addRow("Radius:", self.radius_spinbox)
        form_layout.addRow("Mass:", self.mass_spinbox)
        form_layout.addRow("Color:", self.color_button)

        presets_title = QLabel("Presets")
        presets_title.setStyleSheet("font-weight: bold; margin-top: 10px;")
        
        presets = {
            "Default": {"radius": 15.0, "mass": 1.0, "color": QColor("#9b59b6")},
            "Bouncy": {"radius": 20.0, "mass": 0.8, "color": QColor("#2ecc71")},
            "Heavy": {"radius": 25.0, "mass": 10.0, "color": QColor("#34495e")},
            "Dust": {"radius": 5.0, "mass": 0.1, "color": QColor("#f1c40f")}
        }

        presets_layout = QHBoxLayout()
        for name, props in presets.items():
            btn = QPushButton(name)
            btn.setStyleSheet("""
                QPushButton {
                    background-color: #9b59b6;
                    border: 1px solid #9b59b6;
                    color: white;
                    border-radius: 6px;
                    padding: 6px 12px;
                    font-weight: bold;
                    font-size: 11px;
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
            btn.clicked.connect(lambda _, p=props: self.preset_applied.emit(p))
            presets_layout.addWidget(btn)

        main_layout.addWidget(title)
        main_layout.addLayout(form_layout)
        main_layout.addWidget(presets_title)
        main_layout.addLayout(presets_layout)
        main_layout.addStretch()

        self.radius_spinbox.valueChanged.connect(self.radius_changed.emit)
        self.mass_spinbox.valueChanged.connect(self.mass_changed.emit)
        self.color_button.clicked.connect(self.open_color_picker)

    def set_values(self, radius, mass, color):
        self.radius_spinbox.blockSignals(True)
        self.mass_spinbox.blockSignals(True)
        self.radius_spinbox.setValue(radius)
        self.mass_spinbox.setValue(mass)
        self.current_color = color
        self.update_color_button(color)
        self.radius_spinbox.blockSignals(False)
        self.mass_spinbox.blockSignals(False)

    def open_color_picker(self):
        color = QColorDialog.getColor(self.current_color, self, "Select a Color")
        if color.isValid():
            self.current_color = color
            self.update_color_button(color)
            self.color_changed.emit(color)

    def update_color_button(self, color: QColor):
        self.color_button.setStyleSheet(f"background-color: {color.name()}; border: 1px solid #ffffff;")