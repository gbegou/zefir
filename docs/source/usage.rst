Usage Guide
===========

Launching the GUI
-----------------

The easiest way to start using ZEFIR is through its graphical interface:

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

Creating Flows
--------------

1. **Add Elementary Flows**:
   - Select a flow type from the dropdown in the left panel
   - Click "Add" to create a new flow
   - Adjust parameters using the spin boxes

2. **Flow Types Available**:
   - **Uniform Flow**: Constant velocity field
   - **Source/Sink**: Radial flow from/to a point
   - **Doublet**: Dipole flow pattern
   - **Vortex**: Rotational flow around a point
   - **Power Law**: Corner flows with exponent β

3. **Positioning Flows**:
   - **Manual**: Enter x,y coordinates in the parameter panel
   - **Interactive**: Enable "Mouse Placement Mode" and click on the plot

Visualization Modes
-------------------

Switch between different visualization modes using the radio buttons in the right panel:

- **Streamlines**: Shows lines of constant stream function (ψ)
- **Potential Lines**: Shows lines of constant potential (φ)
- **Velocity Magnitude**: Color-coded plot of |V|
- **Pressure Coefficient**: Color-coded plot of Cp = 1 - (V/V∞)²

Customization
-------------

- **Contour Levels**: Adjust the number of contour lines (10-100)
- **Grid Resolution**: Set the computational grid size (50-500 points)
- **Domain**: Default is x,y ∈ [-2, 2] (can be modified in code)

Programmatic Usage
------------------

You can also use ZEFIR programmatically:

.. code-block:: python

   from zefir.potential import UniformFlow, SourceFlow, PotentialSuperposition
   import numpy as np

   # Create flows
   flow = PotentialSuperposition()
   flow.append(UniformFlow((1.0, 0.0)))
   flow.append(SourceFlow(1.0, (-0.3, 0.0)))
   flow.append(SourceFlow(-1.0, (0.3, 0.0)))

   # Evaluate on a grid
   x = np.linspace(-2, 2, 200)
   y = np.linspace(-2, 2, 200)
   X, Y = np.meshgrid(x, y, indexing='ij')
   Z = X + 1j*Y

   # Get potential and velocity
   potential = flow(Z)
   velocity = flow.velocity(Z)

Examples
--------

See the ``sandbox/`` directory for example scripts demonstrating various flow configurations.