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

Features
--------
- Add multiple flow types: Uniform Flow, Source/Sink, Doublet, Vortex, Power Law
- Edit flow parameters in real-time (velocity, strength, position, etc.)
- Visualize streamlines, velocity contours, and potential lines
- Interactive mouse placement for flows with position
- Superposition of multiple flows with real-time updates
- Debug logging with configurable levels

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

Command Line Usage
------------------
Launch with debug logging:

.. code-block:: bash

    python -m zefir potentialflow --log-level DEBUG

Launch in fullscreen mode:

.. code-block:: bash

    python -m zefir potentialflow --fullscreen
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