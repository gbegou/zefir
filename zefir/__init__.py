"""
ZEFIR - Potential Flow Visualization Tool

A Python package for creating and visualizing potential flows using
elementary flow superposition.
"""

from .__about__ import __version__

__all__ = ["__version__"]

def run_gui():
    """Lazy import of GUI to avoid circular dependencies."""
    from .potential import main
    return main()