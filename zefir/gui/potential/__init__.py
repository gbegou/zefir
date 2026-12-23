"""
GUI module for potential flow visualization.

This subpackage provides an interactive PySide6-based GUI for creating
and visualizing potential flows with elementary flow superposition.

The GUI consists of:
- **Main Window**: Top-level window with dockable panels
- **Plot Widget**: Matplotlib embedded widget for flow visualization
- **Flow Manager**: Controls for adding, editing, and removing flows with single-flow parameter editing
- **Visualization Panel**: Settings for display options (streamlines, contours, etc.)
- **Log Panel**: Interactive logging viewer with level filtering

Features
--------
- Add multiple flow types: Uniform Flow, Source/Sink, Doublet, Vortex, Power Law
- Streamlined UI with single-flow parameter editing (only selected flow parameters are shown)
- Real-time parameter editing with immediate visualization updates
- Visualize streamlines, velocity contours, and potential lines
- Interactive mouse placement for flows with position
- Superposition of multiple flows with real-time updates
- Debug logging with configurable levels and comprehensive debug messages

UI Organization
---------------
The flow manager panel is organized into sections:
- **Flows Section**: List of all flows with add/remove controls
- **Parameters Section**: Editor for the currently selected flow only
- Placeholder message shown when no flow is selected
- Newly added flows are automatically selected with parameters displayed

Example
-------
To launch the GUI:

.. code-block:: python

    from zefir.gui.potential import PotentialFlowGUI
    import sys
    from PySide6.QtWidgets import QApplication

    app = QApplication(sys.argv)
    window = PotentialFlowGUI()
    window.show()
    sys.exit(app.exec())

Or simply:

.. code-block:: python

    from zefir.gui.potential import main
    main()

Command Line Usage
------------------
Launch with debug logging:

.. code-block:: bash

    python -m zefir potentialflow --log-level DEBUG

Launch in fullscreen mode:

.. code-block:: bash

    python -m zefir potentialflow --fullscreen

Debug Mode
----------
Use ``--log-level DEBUG`` to enable comprehensive debug logging that shows:
- Flow creation and widget setup (``*** ADD FLOW:``)
- Flow removal operations (``*** REMOVE FLOW:``)
- Selection changes and parameter display (``*** SELECTION:``)
- Editor clearing operations (``*** CLEAR EDITOR:``)
- Parameter updates with widget tree traversal (``*** PARAMETER CHANGED:``)
- Flow instance updates with ID tracking (``*** UPDATE FLOW:``)
"""

import argparse
from .main_window import PotentialFlowGUI, main
from zefir.logging import QtLogHandler, LogLevel, configure_log, info, debug, error

__all__ = ["PotentialFlowGUI", "main", "QtLogHandler", "LogLevel", "configure_log", "info", "debug", "error"]


def get_parser() -> argparse.ArgumentParser:
    """
    Return an argument parser for the potential flow GUI.
    
    This function is used by the main CLI to register this GUI as a subcommand.
    
    Returns
    -------
    argparse.ArgumentParser
        Parser configured for potential flow GUI options
    """
    parser = argparse.ArgumentParser(
        prog="potentialflow",
        description="Launch the potential flow visualization GUI"
    )
    
    parser.add_argument(
        "--log-level",
        choices=["DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"],
        default="INFO",
        help="Set the logging level (default: INFO)"
    )
    
    parser.add_argument(
        "--fullscreen",
        action="store_true",
        help="Start the GUI in fullscreen mode"
    )
    
    return parser


def run_from_args(args: argparse.Namespace) -> int:
    """
    Run the potential flow GUI with parsed arguments.
    
    Parameters
    ----------
    args : argparse.Namespace
        Parsed command-line arguments
        
    Returns
    -------
    int
        Exit code (0 for success)
    """
    # Configure logging based on arguments
    level = getattr(LogLevel, args.log_level, LogLevel.INFO)
    configure_log(level=level)
    
    info("Launching Potential Flow GUI")
    debug(f"Fullscreen mode: {args.fullscreen}")
    
    # Launch the GUI
    main()
    
    return 0