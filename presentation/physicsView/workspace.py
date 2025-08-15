from PyQt6.QtWidgets import QWidget, QPushButton, QVBoxLayout, QHBoxLayout, QMessageBox, QApplication
from PyQt6.QtCore import Qt, QPoint, QPointF, QRectF, QTimer, pyqtSlot, pyqtSignal, QElapsedTimer
from PyQt6.QtGui import QPainter, QBrush, QPen, QColor, QFont
import qtawesome as qta

from core.math.vector import Vector2D
from core.physicsWorld import PhysicsWorld
from core.forceGenerators import GravityForce
from models.particle import ParticleModel
from core.collision import detector
from themes.colorPalette import ColorPalette

class Canvas(QWidget):
    editing_toggled = pyqtSignal(dict)
    debug_info_updated = pyqtSignal(dict)
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setMouseTracking(True)
        self.setAutoFillBackground(True)
        palette = self.palette()
        palette.setColor(self.backgroundRole(), QColor("#1e1e1e"))
        self.setPalette(palette)
        
        self.engine = PhysicsWorld()
        self.gravity_generator = GravityForce(Vector2D(0.0, 980.0))
        self.models = []

        self.edit_mode = "IDLE"
        self.selected_model = None
        self.mouse_pos = QPoint()
        
        self.default_radius = 15.0
        self.default_mass = 1.0
        self.default_color = QColor("#9b59b6")

        self.simulation_timer = QTimer(self)
        self.simulation_timer.setInterval(16)
        self.simulation_timer.timeout.connect(self.update_simulation)
        self.simulation_timer.start()

        self.spawn_timer = QTimer(self)
        self.spawn_timer.setInterval(50)
        self.spawn_timer.timeout.connect(self.spawn_particle_at_cursor)
        self.is_spawning = False

        self.show_fps = False
        self.current_fps = 0
        self.frame_count = 0
        self.fps_timer = QElapsedTimer()
        self.fps_timer.start()
        
        # Time scale for simulation speed control
        self.time_scale = 1.0

    def toggle_fps_display(self):
        self.show_fps = not self.show_fps
        
    def set_time_scale(self, scale):
        """Set the time scale for simulation speed control"""
        self.time_scale = max(0.1, min(10.0, scale))  # Clamp between 0.1x and 10x speed
        
    def _format_energy(self, energy_joules):
        """Format energy in Joules with appropriate SI prefixes"""
        if energy_joules == 0:
            return "0 J"
        
        # Define SI prefixes
        prefixes = [
            (1e-12, "pJ"),   # picojoules
            (1e-9, "nJ"),    # nanojoules
            (1e-6, "μJ"),    # microjoules
            (1e-3, "mJ"),    # millijoules
            (1, "J"),        # joules
            (1e3, "kJ"),     # kilojoules
            (1e6, "MJ"),     # megajoules
            (1e9, "GJ"),     # gigajoules
        ]
        
        # Find the most appropriate prefix
        for threshold, prefix in reversed(prefixes):
            if energy_joules >= threshold:
                value = energy_joules / threshold
                if value >= 100:
                    return f"{value:.0f} {prefix}"
                elif value >= 10:
                    return f"{value:.1f} {prefix}"
                else:
                    return f"{value:.2f} {prefix}"
        
        # Fallback for very small values
        return f"{energy_joules:.2e} J"

    @pyqtSlot(dict)
    def apply_preset(self, preset):
        self.default_radius = preset['radius']
        self.default_mass = preset['mass']
        self.default_color = preset['color']
        
        if self.edit_mode == "ADDING":
            props = {"radius": self.default_radius, "mass": self.default_mass, "color": self.default_color}
            self.editing_toggled.emit(props)

    @pyqtSlot(float)
    def update_properties(self, new_value, prop_name):
        if self.edit_mode == "ADDING":
            if prop_name == "radius": self.default_radius = new_value
            elif prop_name == "mass": self.default_mass = new_value
            elif prop_name == "color": self.default_color = new_value
        elif self.edit_mode == "EDITING" and self.selected_model:
            if prop_name == "radius": self.selected_model.body.radius = new_value
            elif prop_name == "mass": 
                self.selected_model.body.mass = new_value
                self.selected_model.body.inverse_mass = 1.0 / new_value if new_value > 0 else 0
            elif prop_name == "color": self.selected_model.color = new_value.name()
            self.update()

    def update_simulation(self):
        self.frame_count += 1
        elapsed = self.fps_timer.elapsed()
        if elapsed > 1000:
            self.current_fps = self.frame_count / (elapsed / 1000.0)
            self.fps_timer.restart()
            self.frame_count = 0

        dt = (self.simulation_timer.interval() / 1000.0) * self.time_scale
        
        contacts = self.engine.update(dt)

        total_energy = sum(m.body.get_kinetic_energy() for m in self.models)
        
        # Format energy with appropriate SI prefixes
        energy_formatted = self._format_energy(total_energy)
        
        self.debug_info_updated.emit({
            "count": len(self.models),
            "contacts": len(contacts),
            "energy": energy_formatted,
            "fps": self.current_fps
        })

        self.update()

    def enter_add_particle_mode(self):
        self.edit_mode = "ADDING"
        self.selected_model = None
        self.setCursor(Qt.CursorShape.BlankCursor)
        props = {"radius": self.default_radius, "mass": self.default_mass, "color": self.default_color}
        self.editing_toggled.emit(props)
        self.update()
        
    def deselect_all(self):
        self.edit_mode = "IDLE"
        self.selected_model = None
        self.editing_toggled.emit({})
        self.update()

    def play_simulation(self):
        if not self.simulation_timer.isActive(): self.simulation_timer.start()

    def pause_simulation(self):
        if self.simulation_timer.isActive(): self.simulation_timer.stop()

    def prompt_clear_scene(self):
        self.pause_simulation()
        reply = QMessageBox.question(self, "Confirm Clear", "Are you sure you want to clear the scene?", QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No, QMessageBox.StandardButton.No)
        if reply == QMessageBox.StandardButton.Yes: self.clear_scene()
        else: self.play_simulation()
    
    def clear_scene(self):
        self.models.clear()
        self.engine.clear()
        self.deselect_all()

    def spawn_particle_at_cursor(self):
        pos_vec = Vector2D(self.mouse_pos.x(), self.mouse_pos.y())
        new_model = ParticleModel(position=pos_vec, radius=self.default_radius, mass=self.default_mass, color=self.default_color.name())
        self.models.append(new_model)
        self.engine.add_body(new_model.body)
        self.engine.add_force_generator(new_model.body, self.gravity_generator)
        self.update()

    def paintEvent(self, event):
        super().paintEvent(event)
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        
        for model in self.models:
            painter.setBrush(QBrush(QColor(model.color)))
            painter.setPen(Qt.PenStyle.NoPen)
            center = QPointF(model.body.position.x, model.body.position.y)
            painter.drawEllipse(center, model.body.radius, model.body.radius)
        
        if self.selected_model:
            painter.setBrush(Qt.BrushStyle.NoBrush)
            pen = QPen(Qt.GlobalColor.white, 2)
            painter.setPen(pen)
            center = QPointF(self.selected_model.body.position.x, self.selected_model.body.position.y)
            painter.drawEllipse(center, self.selected_model.body.radius + 3, self.selected_model.body.radius + 3)

        if self.edit_mode == "ADDING":
            preview_pen = QPen(QColor("#ffffff"), 1, Qt.PenStyle.DashLine)
            painter.setPen(preview_pen)
            painter.setBrush(Qt.BrushStyle.NoBrush)
            painter.drawEllipse(QPointF(self.mouse_pos), self.default_radius, self.default_radius)
        
        if self.show_fps:
            painter.save()
            painter.setPen(Qt.GlobalColor.white)
            painter.setFont(QFont("Arial", 12))
            painter.drawText(10, 20, f"FPS: {self.current_fps:.2f}")
            painter.restore()

    def mouseMoveEvent(self, event):
        self.mouse_pos = event.position().toPoint()
        if self.edit_mode == "ADDING": self.update()

    def mousePressEvent(self, event):
        if event.button() != Qt.MouseButton.LeftButton: return

        if self.edit_mode == "ADDING":
            is_alt_pressed = QApplication.keyboardModifiers() & Qt.KeyboardModifier.AltModifier
            
            if is_alt_pressed:
                self.is_spawning = True
                self.spawn_particle_at_cursor()
                self.spawn_timer.start()
            else:
                self.spawn_particle_at_cursor()
                self.setCursor(Qt.CursorShape.ArrowCursor)
                self.deselect_all()
            return
        
        if not self.simulation_timer.isActive():
            for model in reversed(self.models):
                pos = QPointF(model.body.position.x, model.body.position.y)
                if (event.position() - pos).manhattanLength() < model.body.radius:
                    self.selected_model = model
                    self.edit_mode = "EDITING"
                    props = {"radius": model.body.radius, "mass": model.body.mass, "color": QColor(model.color)}
                    self.editing_toggled.emit(props)
                    self.update()
                    return
            self.deselect_all()

    def mouseReleaseEvent(self, event):
        if event.button() == Qt.MouseButton.LeftButton and self.is_spawning:
            self.is_spawning = False
            self.spawn_timer.stop()
            self.setCursor(Qt.CursorShape.ArrowCursor)
            self.deselect_all()
            
    def resizeEvent(self, event):
        super().resizeEvent(event)
        self.engine.bounds = QRectF(self.rect())

class Workspace(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)
        self.canvas = Canvas()
        controls_widget = QWidget()
        controls_widget.setObjectName("Sidebar")
        controls_layout = QHBoxLayout(controls_widget)
        play_button = QPushButton()
        play_button.setIcon(qta.icon('fa5s.play', color='white'))
        play_button.setText("Play")
        
        pause_button = QPushButton()
        pause_button.setIcon(qta.icon('fa5s.pause', color='white'))
        pause_button.setText("Pause")
        
        clean_button = QPushButton()
        clean_button.setIcon(qta.icon('fa5s.trash-alt', color='white'))
        clean_button.setText("Clean")
        
        # Apply consistent styling to all buttons
        button_style = f"""
            QPushButton {{
                background-color: {ColorPalette.ACCENT_PRIMARY};
                border: 1px solid {ColorPalette.ACCENT_PRIMARY};
                border-radius: 6px;
                color: {ColorPalette.TEXT_ACCENT};
                font-weight: bold;
                padding: 8px 16px;
                min-height: 20px;
                font-size: 12px;
            }}
            QPushButton:hover {{
                background-color: {ColorPalette.ACCENT_HOVER};
                border-color: {ColorPalette.ACCENT_HOVER};
            }}
            QPushButton:pressed {{
                background-color: {ColorPalette.ACCENT_PRESSED};
            }}
        """
        
        play_button.setStyleSheet(button_style)
        pause_button.setStyleSheet(button_style)
        clean_button.setStyleSheet(button_style)
        
        # Speed control buttons
        speed_1x_button = QPushButton("1x")
        speed_1x_button.setFixedWidth(45)
        speed_1x_button.setCheckable(True)
        speed_1x_button.setChecked(True)
        speed_1x_button.setStyleSheet(f"""
            QPushButton {{
                background-color: {ColorPalette.ACCENT_PRIMARY};
                border: 1px solid {ColorPalette.ACCENT_PRIMARY};
                border-radius: 6px;
                color: {ColorPalette.TEXT_ACCENT};
                font-weight: bold;
                font-size: 11px;
                padding: 4px;
            }}
            QPushButton:checked {{
                background-color: {ColorPalette.ACCENT_PRIMARY};
                border-color: {ColorPalette.ACCENT_HOVER};
            }}
            QPushButton:hover {{
                background-color: {ColorPalette.ACCENT_HOVER};
                border-color: {ColorPalette.ACCENT_HOVER};
            }}
        """)
        
        speed_2x_button = QPushButton("2x")
        speed_2x_button.setFixedWidth(45)
        speed_2x_button.setCheckable(True)
        speed_2x_button.setStyleSheet(f"""
            QPushButton {{
                background-color: {ColorPalette.ACCENT_PRIMARY};
                border: 1px solid {ColorPalette.ACCENT_PRIMARY};
                border-radius: 6px;
                color: {ColorPalette.TEXT_ACCENT};
                font-weight: bold;
                font-size: 11px;
                padding: 4px;
            }}
            QPushButton:checked {{
                background-color: {ColorPalette.ACCENT_PRIMARY};
                border-color: {ColorPalette.ACCENT_HOVER};
            }}
            QPushButton:hover {{
                background-color: {ColorPalette.ACCENT_HOVER};
                border-color: {ColorPalette.ACCENT_HOVER};
            }}
        """)
        
        # Make speed buttons mutually exclusive
        speed_1x_button.clicked.connect(lambda: self._set_speed(1.0, speed_1x_button, speed_2x_button))
        speed_2x_button.clicked.connect(lambda: self._set_speed(2.0, speed_2x_button, speed_1x_button))
        
        controls_layout.addStretch()
        controls_layout.addWidget(play_button)
        controls_layout.addWidget(pause_button)
        controls_layout.addWidget(clean_button)
        controls_layout.addWidget(speed_1x_button)
        controls_layout.addWidget(speed_2x_button)
        controls_layout.addStretch()
        main_layout.addWidget(self.canvas)
        main_layout.addWidget(controls_widget)
        main_layout.setStretch(0, 1)
        play_button.clicked.connect(self.canvas.play_simulation)
        pause_button.clicked.connect(self.canvas.pause_simulation)
        clean_button.clicked.connect(self.canvas.prompt_clear_scene)
        
    def _set_speed(self, speed, active_button, other_button):
        """Set simulation speed and update button states"""
        self.canvas.set_time_scale(speed)
        active_button.setChecked(True)
        other_button.setChecked(False)