"""
Main window for the Potential Flow GUI application.
"""

from PySide6.QtWidgets import (
    QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QDockWidget, QPushButton, QMessageBox, QApplication
)
from PySide6.QtCore import Qt, Slot
from PySide6.QtGui import QAction, QIcon
import os
import json
from pathlib import Path

from .plot_widget import PotentialFlowPlotWidget
from .flow_widgets import FlowListManager
from .visualization_panel import VisualizationPanel
from .log_widget import LogWidget
from zefir.logging import configure_log, info, debug, error, QtLogHandler, LogLevel, add_handler


class PotentialFlowGUI(QMainWindow):
    """Main application window for potential flow visualization."""
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self._setup_logging()
        self._setup_ui()
        self._setup_connections()
        self._setup_menu()
        self._set_window_icon()
        info("GUI initialized successfully")
    
    def _set_window_icon(self):
        """Set the window icon from the logo files."""
        # Try to find the favicon in the logo directory
        logo_dir = os.path.join(os.path.dirname(__file__), "..", "logo")
        favicon_path = os.path.join(logo_dir, "favicon.svg")
        
        if os.path.exists(favicon_path):
            self.setWindowIcon(QIcon(favicon_path))
            debug(f"Window icon set from: {favicon_path}")
        else:
            debug("Window icon not found, using default icon")
        
    def _setup_logging(self):
        """Set up logging for the GUI."""
        # Note: Logging is already configured in run_from_args() based on --log-level argument
        # This method only creates the Qt handler for GUI log display
        self.qt_handler = QtLogHandler()
        
    def _setup_ui(self):
        """Set up the main user interface."""
        self.setWindowTitle("ZEFIR - Potential Flow Visualizer")
        self.resize(1400, 900)
        
        # Central widget
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        main_layout = QHBoxLayout(central_widget)
        
        # Left dock: Flow management
        self.flow_dock = QDockWidget("Elementary Flows", self)
        self.flow_dock.setAllowedAreas(Qt.LeftDockWidgetArea | Qt.RightDockWidgetArea)
        self.flow_manager = FlowListManager()
        self.flow_dock.setWidget(self.flow_manager)
        self.addDockWidget(Qt.LeftDockWidgetArea, self.flow_dock)
        
        # Right dock: Visualization options
        self.vis_dock = QDockWidget("Visualization", self)
        self.vis_dock.setAllowedAreas(Qt.LeftDockWidgetArea | Qt.RightDockWidgetArea)
        self.vis_panel = VisualizationPanel()
        self.vis_dock.setWidget(self.vis_panel)
        self.addDockWidget(Qt.RightDockWidgetArea, self.vis_dock)
        
        # Bottom dock: Log panel
        self.log_dock = QDockWidget("Log Console", self)
        self.log_dock.setAllowedAreas(Qt.BottomDockWidgetArea | Qt.TopDockWidgetArea)
        self.log_widget = LogWidget()
        self.log_dock.setWidget(self.log_widget)
        self.addDockWidget(Qt.BottomDockWidgetArea, self.log_dock)
        
        # Connect Qt handler to log widget
        self.qt_handler.log_signal.connect(self.log_widget.add_log)
        
        # Add handler to logger
        add_handler(self.qt_handler)
        
        # Central plot area
        self.plot_widget = PotentialFlowPlotWidget()
        main_layout.addWidget(self.plot_widget)
        
    def _setup_connections(self):
        """Set up signal connections between components."""
        # Flow manager -> Plot
        self.flow_manager.flow_changed.connect(self._update_flows)
        
        # Visualization panel -> Plot
        self.vis_panel.mode_changed.connect(self.plot_widget.set_visualization_mode)
        self.vis_panel.levels_changed.connect(self.plot_widget.set_contour_levels)
        self.vis_panel.resolution_changed.connect(self.plot_widget.set_resolution)
        self.vis_panel.mouse_mode_toggled.connect(self.plot_widget.set_mouse_mode)
        
        # Plot -> Flow manager (for mouse placement)
        self.plot_widget.mouse_clicked.connect(self._on_mouse_click)
        
    def _setup_menu(self):
        """Set up the menu bar."""
        menubar = self.menuBar()
        
        # File menu
        file_menu = menubar.addMenu("File")
        
        save_action = QAction("Save Configuration", self)
        save_action.setShortcut("Ctrl+S")
        save_action.triggered.connect(self._save_config)
        file_menu.addAction(save_action)
        
        load_action = QAction("Load Configuration", self)
        load_action.setShortcut("Ctrl+O")
        load_action.triggered.connect(self._load_config)
        file_menu.addAction(load_action)
        
        file_menu.addSeparator()
        
        exit_action = QAction("Exit", self)
        exit_action.setShortcut("Ctrl+Q")
        exit_action.triggered.connect(self.close)
        file_menu.addAction(exit_action)
        
        # Help menu
        help_menu = menubar.addMenu("Help")
        
        about_action = QAction("About", self)
        about_action.triggered.connect(self._show_about)
        help_menu.addAction(about_action)
        
    @Slot()
    def _update_flows(self):
        """Update the plot with current flows."""
        flows = self.flow_manager.get_all_flows()
        self.plot_widget.set_flows(flows)
        
    @Slot(float, float)
    def _on_mouse_click(self, x: float, y: float):
        """Handle mouse click in placement mode."""
        # Get currently selected flow index
        selected_row = self.flow_manager.flow_list.currentRow()
        if selected_row < 0:
            # No flow selected, create a new source at the clicked position
            from zefir.potential import SingularSourceFlow
            self.flow_manager._add_flow(SingularSourceFlow(1.0, (x, y)))
        else:
            # Update position of selected flow
            self.flow_manager.set_flow_position(selected_row, x, y)
            
        # Disable mouse mode after placement
        self.vis_panel.mouse_mode_btn.setChecked(False)
        
    @Slot()
    def _save_config(self):
        """Save current configuration to file."""
        from PySide6.QtWidgets import QFileDialog
        from PySide6.QtCore import QDir
        from zefir.config import Configuration
        from zefir.logging import info, error
        
        # Get file path from user
        file_path, _ = QFileDialog.getSaveFileName(
            self,
            "Save Configuration",
            "",
            "JSON Files (*.json);;All Files (*)"
        )
        
        if not file_path:
            return  # User cancelled
        
        try:
            # Ensure .json extension
            if not file_path.endswith('.json'):
                file_path += '.json'
            
            # Create configuration
            config = Configuration(
                flows=self.flow_manager.get_configuration(),
                visualization=self.vis_panel.get_configuration()
            )
            
            # Save to file
            config.save(Path(file_path))
            info(f"Configuration saved to {file_path}")
            QMessageBox.information(self, "Save", f"Configuration successfully saved to:\n{file_path}")
        except Exception as e:
            error(f"Failed to save configuration: {e}")
            QMessageBox.critical(self, "Save Error", f"Failed to save configuration:\n{str(e)}")
    
    @Slot()
    def _load_config(self):
        """Load configuration from file."""
        from PySide6.QtWidgets import QFileDialog
        from zefir.config import Configuration
        from zefir.logging import info, error
        
        # Get file path from user
        file_path, _ = QFileDialog.getOpenFileName(
            self,
            "Load Configuration",
            "",
            "JSON Files (*.json);;All Files (*)"
        )
        
        if not file_path:
            return  # User cancelled
        
        try:
            # Load configuration
            config = Configuration.load(Path(file_path))
            
            # Apply flows
            self.flow_manager.load_configuration(config.complex)
            
            # Apply visualization settings
            self.vis_panel.load_configuration(config.visualization)
            
            # Update plot
            self._update_flows()
            
            info(f"Configuration loaded from {file_path}")
            QMessageBox.information(self, "Load", f"Configuration successfully loaded from:\n{file_path}")
        except FileNotFoundError:
            error(f"Configuration file not found: {file_path}")
            QMessageBox.critical(self, "Load Error", f"File not found:\n{file_path}")
        except json.JSONDecodeError as e:
            error(f"Invalid JSON in configuration file: {e}")
            QMessageBox.critical(self, "Load Error", f"Invalid JSON file:\n{str(e)}")
        except Exception as e:
            error(f"Failed to load configuration: {e}")
            QMessageBox.critical(self, "Load Error", f"Failed to load configuration:\n{str(e)}")
        
    @Slot()
    def _show_about(self):
        """Show about dialog."""
        QMessageBox.about(
            self,
            "About ZEFIR",
            "ZEFIR - Potential Flow Visualizer\n\n"
            "An interactive tool for creating and visualizing\n"
            "potential flows using elementary flow superposition.\n\n"
            "Built with PySide6 and Matplotlib"
        )


def main():
    """Main entry point for the application."""
    import sys
    app = QApplication(sys.argv)
    
    window = PotentialFlowGUI()
    window.show()
    
    sys.exit(app.exec())


if __name__ == "__main__":
    main()