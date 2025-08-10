from PyQt6.QtWidgets import QWidget, QPushButton, QHBoxLayout
from PyQt6.QtCore import Qt, pyqtSignal, pyqtSlot

from .sidebar import Sidebar
from .workspace import Workspace 
from .propertiesPanel import PropertiesPanel

class PhysicsView(QWidget):
    back_clicked = pyqtSignal()

    def __init__(self, parent=None):
        super().__init__(parent)
        
        main_layout = QHBoxLayout(self)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)

        self.sidebar = Sidebar()
        self.workspace = Workspace()
        
        canvas = self.workspace.canvas
        self.properties_panel = PropertiesPanel(
            canvas.default_radius, canvas.default_mass, canvas.default_color
        )
        self.properties_panel.hide()
        
        main_layout.addWidget(self.sidebar)
        main_layout.addWidget(self.workspace)
        main_layout.addWidget(self.properties_panel)
        main_layout.setStretch(1, 1)

        self.maximize_button = QPushButton("+")
        self.maximize_button.setObjectName("SidebarControlButton")
        self.maximize_button.setParent(self)
        self.maximize_button.hide()
        
        self.sidebar.back_clicked.connect(self.back_clicked.emit)
        self.sidebar.add_particle_clicked.connect(canvas.enter_add_particle_mode)
        self.sidebar.visibility_changed.connect(self.on_sidebar_visibility_changed)
        
        self.maximize_button.clicked.connect(self.sidebar.toggle)

        canvas.editing_toggled.connect(self.on_editing_toggled)
        self.properties_panel.radius_changed.connect(lambda r: canvas.update_properties(r, "radius"))
        self.properties_panel.mass_changed.connect(lambda m: canvas.update_properties(m, "mass"))
        self.properties_panel.color_changed.connect(lambda c: canvas.update_properties(c, "color"))

    @pyqtSlot()
    def toggle_debug_overlay(self):
        self.workspace.canvas.toggle_fps_display()

    @pyqtSlot(dict)
    def on_editing_toggled(self, props):
        if not props:
            self.properties_panel.hide()
        else:
            self.properties_panel.set_values(
                props["radius"], props["mass"], props["color"]
            )
            self.properties_panel.show()

    def on_sidebar_visibility_changed(self, is_visible):
        if is_visible:
            self.maximize_button.hide()
        else:
            self.maximize_button.show()
            self.maximize_button.move(10, 10)

    def resizeEvent(self, event):
        super().resizeEvent(event)
        if not self.sidebar.is_visible:
            self.maximize_button.move(10, 10)