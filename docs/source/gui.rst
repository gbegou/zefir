GUI Documentation
=================

The ZEFIR GUI provides an interactive environment for creating and visualizing potential flows.

Architecture
------------

The GUI is built with a modular architecture using PySide6:

- **Main Window** (``main_window.py``): Top-level window with dockable panels
- **Plot Widget** (``plot_widget.py``): Matplotlib embedded widget for visualization
- **Flow Manager** (``flow_widgets.py``): Controls for adding/editing flows
- **Visualization Panel** (``visualization_panel.py``): Display options and settings

Components
----------

Main Window
~~~~~~~~~~~

.. autoclass:: zefir.potential.gui.main_window.PotentialFlowGUI
   :members:
   :undoc-members:
   :show-inheritance:

Plot Widget
~~~~~~~~~~~

.. autoclass:: zefir.potential.gui.plot_widget.PotentialFlowPlotWidget
   :members:
   :undoc-members:
   :show-inheritance:

Flow Widgets
~~~~~~~~~~~~

.. autoclass:: zefir.potential.gui.flow_widgets.FlowListManager
   :members:
   :undoc-members:
   :show-inheritance:

.. autoclass:: zefir.potential.gui.flow_widgets.GenericFlowWidget
   :members:
   :undoc-members:
   :show-inheritance:

Visualization Panel
~~~~~~~~~~~~~~~~~~~

.. autoclass:: zefir.potential.gui.visualization_panel.VisualizationPanel
   :members:
   :undoc-members:
   :show-inheritance:

Flow Metadata System
--------------------

Each flow class includes metadata that enables automatic GUI generation:

.. autoclass:: zefir.potential.flows.base.FlowMetadata
   :members:
   :undoc-members:
   :show-inheritance:

Example: Adding a New Flow Type
-------------------------------

To add a new flow type:

1. Create a new module in ``zefir/potential/flows/``
2. Define the flow class with metadata:

.. code-block:: python

   class MyNewFlow(ComplexPotential):
       metadata = FlowMetadata(
           "My Flow Name",
           {
               "parameter1": {
                   "type": "float",
                   "default": 1.0,
                   "min": 0,
                   "max": 10
               }
           },
           has_position=True
       )
       
       def __init__(self, parameter1, center):
           self._param1 = parameter1
           self._center = complex(*center)
       
       def __call__(self, z, deriv=0):
           # Implement your flow
           pass

3. Import it in ``zefir/potential/flows/__init__.py``
4. Add to ``FLOW_TYPES`` in ``FlowListManager``

The GUI will automatically create appropriate input widgets based on the metadata.