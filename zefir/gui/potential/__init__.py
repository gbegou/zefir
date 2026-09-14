"""
GUI module for potential flow visualization.

This subpackage provides an interactive PySide6-based GUI for creating
and visualizing potential flows with elementary flow superposition.

The GUI consists of:
- **Main Window**: Top-level window with dockable panels
- **Plot Widget**: Matplotlib embedded widget for flow visualization
- **Flow Manager**: Controls for adding, editing, and removing flows
- **Visualization Panel**: Settings for display options (streamlines, contours, etc.)
- **Log Panel**: Interactive logging viewer with level filtering

Example
-------
To launch the GUI:

.. code-block:: python

    from zefir.potential import PotentialFlowGUI
    import sys
    from PySide6.QtWidgets import QApplication

    app = QApplication(sys.argv)
    window = PotentialFlowGUI()
    window.show()
    sys.exit(app.exec())

Or simply:

.. code-block:: python

    from zefir.potential import main
    main()
"""

from .main_window import PotentialFlowGUI, main
from zefir.logging import QtLogHandler, LogLevel, configure_log, info, debug, error

__all__ = ["PotentialFlowGUI", "main", "QtLogHandler", "LogLevel", "configure_log", "info", "debug", "error"]