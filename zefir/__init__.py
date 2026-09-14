"""
ZEFIR - Potential Flow Visualization Tool

A Python package for creating and visualizing potential flows using
elementary flow superposition.
"""

from .__about__ import __version__

# Import logging early to configure it
import zefir.logging

# Import potential flows (numerical core)
import zefir.potential

__all__ = ["__version__"]


def run_gui():
    """Launch the potential flow GUI (default)."""
    from .gui.potential import main
    return main()