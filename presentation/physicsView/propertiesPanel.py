from PyQt6.QtWidgets import QWidget, QVBoxLayout, QFormLayout, QDoubleSpinBox, QPushButton, QLabel
from PyQt6.QtGui import QColor
from PyQt6.QtWidgets import QColorDialog
from PyQt6.QtCore import pyqtSignal

class PropertiesPanel(QWidget):
    radius_changed = pyqtSignal(float)
    mass_changed = pyqtSignal(float)
    color_changed = pyqtSignal(QColor)

    def __init__(self, radius, mass, color, parent=None):
        super().__init__(parent)
        self.setObjectName("Sidebar")
        self.setFixedWidth(220)
        
        self.current_color = color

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

        main_layout.addWidget(title)
        main_layout.addLayout(form_layout)
        main_layout.addStretch()

        self.set_values(radius, mass, color)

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