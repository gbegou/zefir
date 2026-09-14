"""
Log widget for displaying and filtering log messages in the GUI.
"""

from PySide6.QtWidgets import QWidget, QGroupBox, QRadioButton, QButtonGroup, QHBoxLayout, QVBoxLayout, QTextEdit
from PySide6.QtCore import Signal, Slot
from PySide6.QtGui import QTextCursor

from zefir.logging import get_logger, LogLevel


class LogWidget(QWidget):
    """Qt widget for displaying log messages with level filtering."""
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self._min_level = LogLevel.DEBUG  # Default show all levels
        self._setup_ui()
        self._setup_logger()
    
    def _setup_ui(self):
        """Set up the log widget UI."""
        layout = QVBoxLayout(self)
        
        # Log level filter group
        filter_group = QGroupBox("Log Level Filter")
        filter_layout = QHBoxLayout()
        
        self.level_buttons = QButtonGroup(self)
        levels = [
            (LogLevel.DEBUG, "Debug"),
            (LogLevel.INFO, "Info"),
            (LogLevel.WARNING, "Warning"),
            (LogLevel.ERROR, "Error"),
            (LogLevel.CRITICAL, "Critical"),
        ]
        
        for i, (level, label) in enumerate(levels):
            radio = QRadioButton(label)
            radio.setChecked(i == 0)  # Default to Debug
            radio.clicked.connect(lambda checked, l=level: self.set_min_level(l))
            self.level_buttons.addButton(radio)
            filter_layout.addWidget(radio)
        
        filter_group.setLayout(filter_layout)
        layout.addWidget(filter_group)
        
        # Log display area
        self.log_display = QTextEdit()
        self.log_display.setReadOnly(True)
        self.log_display.setFontFamily("Consolas, monospace")
        self.log_display.setFontPointSize(9)
        layout.addWidget(self.log_display)
    
    def _setup_logger(self):
        """Set up the Qt log handler."""
        self.logger = get_logger()
        
    @Slot(str, str)
    def add_log(self, message: str, level: str):
        """
        Add a log message to the display.
        
        Parameters
        ----------
        message : str
            The log message
        level : str
            The log level (DEBUG, INFO, WARNING, ERROR, CRITICAL)
        """
        # Check if this level should be displayed
        level_map = {
            "DEBUG": LogLevel.DEBUG,
            "INFO": LogLevel.INFO,
            "WARNING": LogLevel.WARNING,
            "ERROR": LogLevel.ERROR,
            "CRITICAL": LogLevel.CRITICAL,
        }
        
        msg_level = level_map.get(level, LogLevel.INFO)
        if msg_level.value < self._min_level.value:
            return  # Skip messages below minimum level
        
        # Color coding
        colors = {
            "DEBUG": "#888888",
            "INFO": "#0066cc",
            "WARNING": "#ff9900",
            "ERROR": "#cc0000",
            "CRITICAL": "#990000",
        }
        
        color = colors.get(level, "#000000")
        formatted_msg = f'<span style="color:{color}">[{level}]</span> {message}'
        
        self.log_display.append(formatted_msg)
        self.log_display.moveCursor(QTextCursor.End)
    
    def set_min_level(self, level: LogLevel):
        """Set the minimum log level to display."""
        self._min_level = level