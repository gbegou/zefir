"""
ZEFIR - Potential Flow Visualization Tool

A Python package for creating and visualizing potential flows using
elementary flow superposition.
"""

from .__about__ import __version__

# Expose typing module at package level to allow absolute imports
import zefir.typing
# Import logging early to configure it
import zefir.logging


# Import potential flows (numerical core)
import zefir.potential


def run_gui():
    """Launch the potential flow GUI (default)."""
    from .gui.potential import main
    return main()