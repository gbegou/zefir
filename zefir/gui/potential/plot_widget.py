"""
Matplotlib embedded widget for potential flow visualization.
"""

from PySide6.QtWidgets import QWidget, QVBoxLayout
from PySide6.QtCore import Signal, Qt
from PySide6.QtGui import QCursor

from matplotlib.backends.backend_qtagg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure
import matplotlib.pyplot as plt
import numpy as np

from zefir.potential import PotentialSuperposition, ComplexPotential
from zefir.logging import info


class PotentialFlowPlotWidget(QWidget):
    """Matplotlib widget for visualizing potential flows."""
    
    # Signals
    mouse_clicked = Signal(float, float)  # x, y coordinates
    redraw_requested = Signal()
    
    # Visualization modes
    MODE_STREAMLINES = "Streamlines"
    MODE_POTENTIAL = "Potential Lines"
    MODE_VELOCITY = "Velocity Magnitude"
    MODE_PRESSURE = "Pressure Coefficient"
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self._flows = PotentialSuperposition()
        self._visualization_mode = self.MODE_STREAMLINES
        self._x_range = (-2.0, 2.0)
        self._y_range = (-2.0, 2.0)
        self._nx, self._ny = 200, 200
        self._contour_levels = 50
        self._mouse_mode = False  # False = pan/zoom, True = place flow
        
        self._setup_ui()
        self._setup_connections()
        
    def _setup_ui(self):
        """Set up the matplotlib figure and canvas."""
        # Create figure and canvas
        self.figure = Figure(figsize=(10, 8), dpi=100)
        self.canvas = FigureCanvas(self.figure)
        
        # Add axes
        self.ax = self.figure.add_subplot(111)
        
        # Layout
        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.addWidget(self.canvas)
        
        # Initial plot
        self._redraw()
        
    def _setup_connections(self):
        """Set up signal connections."""
        self.redraw_requested.connect(self._redraw)
        
        # Mouse events
        self.canvas.mpl_connect('button_press_event', self._on_mouse_press)
        self.canvas.mpl_connect('button_release_event', self._on_mouse_release)
        self.canvas.mpl_connect('motion_notify_event', self._on_mouse_move)
        
    def _on_mouse_press(self, event):
        """Handle mouse button press."""
        if event.inaxes != self.ax:
            return
            
        if self._mouse_mode and event.button == 1:  # Left click in mouse mode
            self.mouse_clicked.emit(event.xdata, event.ydata)
            
    def _on_mouse_release(self, event):
        """Handle mouse button release."""
        pass
        
    def _on_mouse_move(self, event):
        """Handle mouse movement."""
        pass
    
    def set_flows(self, flows: list):
        """Set the list of flows to visualize."""
        self._flows = PotentialSuperposition()
        for flow in flows:
            self._flows.append(flow)
        info(f"Updated superposition with {len(flows)} flow(s)")
        self._redraw()
        
    def set_visualization_mode(self, mode: str):
        """Set the visualization mode."""
        self._visualization_mode = mode
        self._redraw()
        
    def set_domain(self, x_range: tuple, y_range: tuple):
        """Set the plotting domain."""
        self._x_range = x_range
        self._y_range = y_range
        self._redraw()
        
    def set_resolution(self, nx: int, ny: int):
        """Set the grid resolution."""
        self._nx = nx
        self._ny = ny
        self._redraw()
        
    def set_contour_levels(self, levels: int):
        """Set the number of contour levels."""
        self._contour_levels = levels
        self._redraw()
        
    def set_mouse_mode(self, enabled: bool):
        """Enable/disable mouse placement mode."""
        self._mouse_mode = enabled
        if enabled:
            self.canvas.setCursor(QCursor(Qt.CrossCursor))
        else:
            self.canvas.setCursor(QCursor(Qt.ArrowCursor))
    
    def _redraw(self):
        """Redraw the plot with current settings."""
        from zefir.logging import debug
        debug(f"*** PLOT REDRAW: Starting redraw in {self._visualization_mode} mode")
        self.ax.clear()
        debug(f"*** PLOT REDRAW: Axes cleared")
        
        # Create grid
        xvals = np.linspace(self._x_range[0], self._x_range[1], self._nx)
        yvals = np.linspace(self._y_range[0], self._y_range[1], self._ny)
        xvals, yvals = np.meshgrid(xvals, yvals, indexing="ij")
        zvals = xvals + 1j * yvals
        
        # Compute potential and velocity
        try:
            fvals = self._flows(zvals)
            velocity = self._flows.velocity(zvals)
            vel_magnitude = np.abs(velocity)
            
            # Compute pressure coefficient (assuming free stream velocity = 1)
            # Cp = 1 - (V/V_inf)^2
            cp = 1 - vel_magnitude**2
            
        except Exception as e:
            self.ax.text(0.5, 0.5, f"Error: {str(e)}", 
                        transform=self.ax.transAxes, ha='center')
            self.canvas.draw()
            return
        
        # Plot based on visualization mode
        if self._visualization_mode == self.MODE_STREAMLINES:
            # Plot streamlines (imaginary part of potential)
            contours = self.ax.contour(xvals, yvals, fvals.imag, 
                                      levels=self._contour_levels, 
                                      colors='black', linewidths=0.5)
            self.ax.clabel(contours, inline=True, fontsize=8, fmt='%.2f')
            
        elif self._visualization_mode == self.MODE_POTENTIAL:
            # Plot potential lines (real part of potential)
            contours = self.ax.contour(xvals, yvals, fvals.real,
                                      levels=self._contour_levels,
                                      colors='blue', linewidths=0.5)
            self.ax.clabel(contours, inline=True, fontsize=8, fmt='%.2f')
            
        elif self._visualization_mode == self.MODE_VELOCITY:
            # Plot velocity magnitude
            debug(f"*** PLOT REDRAW: Creating velocity magnitude contour with {self._contour_levels} levels")
            mesh = self.ax.pcolormesh(xvals, yvals, vel_magnitude,
                                     shading='auto', cmap='viridis')
            debug(f"*** PLOT REDRAW: Adding colorbar for velocity")
            self.figure.colorbar(mesh, ax=self.ax, label='|V|')
            
        elif self._visualization_mode == self.MODE_PRESSURE:
            # Plot pressure coefficient
            debug(f"*** PLOT REDRAW: Creating pressure coefficient contour with {self._contour_levels} levels")
            mesh = self.ax.pcolormesh(xvals, yvals, cp,
                                     shading='auto', cmap='RdYlBu_r')
            debug(f"*** PLOT REDRAW: Adding colorbar for pressure")
            self.figure.colorbar(mesh, ax=self.ax, label='Cp')
        debug(f"*** PLOT REDRAW: Redraw complete, calling canvas.draw()")
        self.canvas.draw()
        
        # Configure axes
        self.ax.set_xlim(self._x_range)
        self.ax.set_ylim(self._y_range)
        self.ax.set_aspect('equal', adjustable='box')
        self.ax.grid(True, alpha=0.3)
        self.ax.set_xlabel('x')
        self.ax.set_ylabel('y')
        self.ax.set_title(f'Potential Flow: {self._visualization_mode}')
        
        # Draw
        self.canvas.draw()