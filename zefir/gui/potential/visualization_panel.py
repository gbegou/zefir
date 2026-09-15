"""
Visualization options panel for potential flow GUI.
"""

from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QGroupBox, QRadioButton, 
    QButtonGroup, QSlider, QLabel, QSpinBox, QComboBox
)
from PySide6.QtCore import Signal, Qt


class VisualizationPanel(QWidget):
    """Panel for controlling visualization options."""
    
    # Signals
    mode_changed = Signal(str)
    domain_changed = Signal(tuple, tuple)
    resolution_changed = Signal(int, int)
    levels_changed = Signal(int)
    mouse_mode_toggled = Signal(bool)
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self._setup_ui()
        
    def _setup_ui(self):
        layout = QVBoxLayout(self)
        
        # Visualization mode group
        mode_group = QGroupBox("Visualization Mode")
        mode_layout = QVBoxLayout()
        
        self.mode_buttons = QButtonGroup()
        
        self.streamlines_btn = QRadioButton("Streamlines")
        self.streamlines_btn.setChecked(True)
        self.streamlines_btn.toggled.connect(lambda: self._on_mode_changed("Streamlines") if self.streamlines_btn.isChecked() else None)
        mode_layout.addWidget(self.streamlines_btn)
        self.mode_buttons.addButton(self.streamlines_btn)
        
        self.potential_btn = QRadioButton("Potential Lines")
        self.potential_btn.toggled.connect(lambda: self._on_mode_changed("Potential Lines") if self.potential_btn.isChecked() else None)
        mode_layout.addWidget(self.potential_btn)
        self.mode_buttons.addButton(self.potential_btn)
        
        self.velocity_btn = QRadioButton("Velocity Magnitude")
        self.velocity_btn.toggled.connect(lambda: self._on_mode_changed("Velocity Magnitude") if self.velocity_btn.isChecked() else None)
        mode_layout.addWidget(self.velocity_btn)
        self.mode_buttons.addButton(self.velocity_btn)
        
        self.pressure_btn = QRadioButton("Pressure Coefficient")
        self.pressure_btn.toggled.connect(lambda: self._on_mode_changed("Pressure Coefficient") if self.pressure_btn.isChecked() else None)
        mode_layout.addWidget(self.pressure_btn)
        self.mode_buttons.addButton(self.pressure_btn)
        
        mode_group.setLayout(mode_layout)
        layout.addWidget(mode_group)
        
        # Mouse mode toggle
        self.mouse_mode_btn = QRadioButton("Mouse Placement Mode")
        self.mouse_mode_btn.toggled.connect(self._on_mouse_mode_toggled)
        layout.addWidget(self.mouse_mode_btn)
        
        # Contour levels
        levels_group = QGroupBox("Contour Levels")
        levels_layout = QVBoxLayout()
        
        self.levels_slider = QSlider(Qt.Orientation.Horizontal)
        self.levels_slider.setRange(10, 100)
        self.levels_slider.setValue(50)
        self.levels_slider.valueChanged.connect(self._on_levels_changed)
        levels_layout.addWidget(self.levels_slider)
        
        self.levels_spin = QSpinBox()
        self.levels_spin.setRange(10, 100)
        self.levels_spin.setValue(50)
        self.levels_spin.valueChanged.connect(self._on_levels_spin_changed)
        levels_layout.addWidget(self.levels_spin)
        
        levels_group.setLayout(levels_layout)
        layout.addWidget(levels_group)
        
        # Resolution
        resolution_group = QGroupBox("Grid Resolution")
        resolution_layout = QVBoxLayout()
        
        res_layout_x = QVBoxLayout()
        res_layout_x.addWidget(QLabel("X:"))
        self.nx_spin = QSpinBox()
        self.nx_spin.setRange(50, 500)
        self.nx_spin.setValue(200)
        self.nx_spin.valueChanged.connect(self._on_resolution_changed)
        res_layout_x.addWidget(self.nx_spin)
        resolution_layout.addLayout(res_layout_x)
        
        res_layout_y = QVBoxLayout()
        res_layout_y.addWidget(QLabel("Y:"))
        self.ny_spin = QSpinBox()
        self.ny_spin.setRange(50, 500)
        self.ny_spin.setValue(200)
        self.ny_spin.valueChanged.connect(self._on_resolution_changed)
        res_layout_y.addWidget(self.ny_spin)
        resolution_layout.addLayout(res_layout_y)
        
        resolution_group.setLayout(resolution_layout)
        layout.addWidget(resolution_group)
        
        layout.addStretch()
        
    def _on_mode_changed(self, mode: str):
        """Handle visualization mode change."""
        self.mode_changed.emit(mode)
        
    def _on_mouse_mode_toggled(self, checked: bool):
        """Handle mouse mode toggle."""
        self.mouse_mode_toggled.emit(checked)
        
    def _on_levels_changed(self, value: int):
        """Handle contour levels slider change."""
        self.levels_spin.setValue(value)
        self.levels_changed.emit(value)
        
    def _on_levels_spin_changed(self, value: int):
        """Handle contour levels spinbox change."""
        self.levels_slider.setValue(value)
        self.levels_changed.emit(value)
        
    def _on_resolution_changed(self, value: int):
        """Handle resolution change."""
        self.resolution_changed.emit(self.nx_spin.value(), self.ny_spin.value())
    
    def get_configuration(self):
        """Get current visualization configuration."""
        from zefir.config import VisualizationConfig
        
        # Determine which mode is selected
        if self.streamlines_btn.isChecked():
            show_streamlines = True
            show_contours = False
        elif self.potential_btn.isChecked() or self.velocity_btn.isChecked() or self.pressure_btn.isChecked():
            show_streamlines = False
            show_contours = True
        else:
            show_streamlines = False
            show_contours = True
        
        return VisualizationConfig(
            contour_levels=self.levels_slider.value(),
            resolution=self.nx_spin.value(),  # Using nx as representative resolution
            show_streamlines=show_streamlines,
            show_contours=show_contours
        )
    
    def load_configuration(self, config):
        """Load visualization configuration."""
        from zefir.logging import debug
        
        # Set contour levels
        self.levels_slider.setValue(config.contour_levels)
        self.levels_spin.setValue(config.contour_levels)
        
        # Set resolution
        self.nx_spin.setValue(config.resolution)
        self.ny_spin.setValue(config.resolution)
        
        # Set mode
        if config.show_streamlines:
            self.streamlines_btn.setChecked(True)
        elif config.show_contours:
            self.potential_btn.setChecked(True)
        
        debug(f"Loaded visualization config: {config}")