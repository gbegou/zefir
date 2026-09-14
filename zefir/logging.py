"""
Central logging utilities for zefir.

This module defines:
- a shared logger instance
- a simple configuration helper
- convenience wrapper functions
- a Qt-based log handler for GUI integration
"""
import sys
import logging
import traceback
from typing import Optional
from enum import Enum
import pathlib

class LogLevel(Enum):
    CRITICAL = logging.CRITICAL
    ERROR = logging.ERROR
    WARNING = logging.WARNING
    INFO = logging.INFO
    DEBUG = logging.DEBUG

    def __int__(self) -> int:
        return self.value

INFO_LEVEL = LogLevel.INFO
ERROR_LEVEL = LogLevel.ERROR
WARNING_LEVEL = LogLevel.WARNING
DEBUG_LEVEL = LogLevel.DEBUG
CRITICAL_LEVEL = LogLevel.CRITICAL


LOGGER_NAME = "zefir"

_LOGGER = logging.getLogger(LOGGER_NAME)
_LOGGER.handlers.clear()
# _LOGGER.addHandler(logging.NullHandler())


DEFAULT_FORMATTER = logging.Formatter(
    "[{asctime} {levelname:<6s}] {name:>10s}: {message}",
    style="{"
)

def add_handler(handler):
    """Add a handler to both zefir and third-party loggers."""
    third_party_loggers = ["matplotlib", "PIL"]
    for logger_name in [LOGGER_NAME] + third_party_loggers:
        logging.getLogger(logger_name).addHandler(handler)

def set_level(level: LogLevel = INFO_LEVEL):
    """Set the logging level for zefir and related loggers."""
    third_party_loggers = ["matplotlib", "PIL"]
    for logger_name in [LOGGER_NAME] + third_party_loggers:
        logging.getLogger(logger_name).setLevel(level.value)

def debug(msg: str, *args, **kwargs) -> None:
    _LOGGER.debug(msg, *args, **kwargs)

def info(msg: str, *args, **kwargs) -> None:
    _LOGGER.info(msg, *args, **kwargs)

def warn(msg: str, *args, **kwargs) -> None:
    _LOGGER.warning(msg, *args, **kwargs)

def error(msg: str, *args, **kwargs) -> None:
    _LOGGER.error(msg, *args, **kwargs)

def critical(msg: str, *args, **kwargs) -> None:
    _LOGGER.critical(msg, *args, **kwargs)

def exception(msg: str) -> None:
    _LOGGER.exception(msg)

def get_logger() -> logging.Logger:
    """
    Return the underlying logger, for advanced use.
    """
    return _LOGGER

class QtLogHandler(logging.Handler):
    """
    A logging handler that emits messages to a Qt signal.
    
    Usage:
        handler = QtLogHandler()
        handler.log_signal.connect(my_slot_function)
        add_handler(handler)
    """
    def __init__(self):
        super().__init__()
        # Create a Qt Signal that can be connected to slots
        from PySide6.QtCore import Signal
        from PySide6.QtCore import QObject
        
        # We need a QObject to hold the signal
        class SignalHolder(QObject):
            log_signal = Signal(str, str)  # message, level
        
        self._signal_holder = SignalHolder()
        self.log_signal = self._signal_holder.log_signal
    
    def emit(self, record):
        """Emit log record to the signal if connected."""
        if self.log_signal is not None:
            msg = self.format(record)
            self.log_signal.emit(msg, record.levelname)

def configure_log(
    *,
    level: LogLevel = INFO_LEVEL,
    fmt: Optional[str] = None,
    datefmt: Optional[str] = None,
    file: Optional[pathlib.Path|str] = None,
    stream: bool = True,
) -> None:
    """
    Configure the zefir logger.
    
    Parameters
    ----------
    level : LogLevel, optional
        Logging level (default: INFO)
    fmt : str, optional
        Custom format string. If None, uses DEFAULT_FORMATTER
    datefmt : str, optional
        Date format string for asctime
    file : pathlib.Path or str, optional
        If provided, logs are written to this file
    stream : bool, optional
        If True, logs are sent to stderr (default: True)
    """
    # Log uncaught exceptions
    def log_exceptions(type, value, tb):
        for line in traceback.TracebackException(type, value, tb).format(chain=True):
            exception(line.rstrip())
        sys.__excepthook__(type, value, tb)  # calls default excepthook
    
    sys.excepthook = log_exceptions
    
    # --- Setup default handler
    _LOGGER.handlers.clear()
    
    if fmt is not None:
        formatter = logging.Formatter(fmt, datefmt=datefmt, style="{")
    else:
        formatter = DEFAULT_FORMATTER
    
    if stream:
        stream_handler = logging.StreamHandler()
        stream_handler.setFormatter(formatter)
        add_handler(stream_handler)
    
    if file is not None:
        file_handler = logging.FileHandler(file)
        file_handler.setFormatter(formatter)
        add_handler(file_handler)
    
    set_level(level)