"""
Entry point for running ZEFIR GUI as a module.

Usage:
    python -m zefir potentialflow    # Launch potential flow GUI
    python -m zefir                  # Launch potential flow GUI (default)
    python -m zefir --help           # Show available commands
"""

import argparse
import sys


def main():
    """Parse arguments and launch the appropriate GUI."""
    parser = argparse.ArgumentParser(
        prog="zefir",
        description="ZEFIR - Potential Flow Visualization Tool"
    )
    
    parser.add_argument(
        "command",
        nargs="?",
        default="potentialflow",
        choices=["potentialflow"],
        help="GUI application to launch (default: potentialflow)"
    )
    
    args = parser.parse_args()
    
    if args.command == "potentialflow":
        from zefir.gui.potential import main as run_potential_gui
        run_potential_gui()
    else:
        parser.print_help()


if __name__ == "__main__":
    main()