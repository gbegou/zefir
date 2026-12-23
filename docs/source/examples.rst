Examples
========

This section contains practical examples demonstrating how to use ZEFIR for various
potential flow simulations.

Tutorial Examples
-----------------

The following examples are available in the ``docs/examples/`` directory:

- **uniform_flow.py** - Basic uniform flow visualization
- **source_sink.py** - Source and sink pair
- **flow_around_cylinder.py** - Classic flow around a circular cylinder
- **corner_flow.py** - Power law corner flows for various angles
- **von_karman_vortex_street.py** - Counter-rotating vortex pair

Scripts for the Courses
-----------------------

These scripts only need ``numpy`` and ``matplotlib``. The numerical method is written
in the file itself, and the parameters to change are at the top:

- **advection.py** - Upwind and centred schemes, effect of the CFL number
- **shock_tube.py** - Finite volumes for the Euler equations, exact solution
- **steady_residual.py** - Convergence of the residual towards a steady solution
- **falkner_skan.py** - Laminar boundary layer with a pressure gradient
- **turbulent_profile.py** - Velocity profile near the wall and log law
- **stokes.py** - Plate suddenly set in motion
- **poiseuille.py** - Flow between two coaxial tubes

Running Examples
----------------

To run any example, simply execute the Python script:

.. code-block:: bash

   python docs/examples/flow_around_cylinder.py

All examples require ``matplotlib`` for visualization.

Example Categories
------------------

**Elementary Flows**
   - ``uniform_flow.py`` - Basic uniform flow
   - ``source_sink.py`` - Source and sink pair

**Combined Flows**
   - ``flow_around_cylinder.py`` - Uniform flow + doublet
   - ``von_karman_vortex_street.py`` - Vortex pair

**Special Flows**
   - ``corner_flow.py`` - Power law corner flows

Each example includes:
- Complete source code
- Explanation of the physics
- Visualization of the flow field
- Comments for customization

Viewing Examples
----------------

The example Python scripts can be viewed directly in the repository:

.. code-block:: bash

   # View on GitHub
   https://github.com/gbegou/zefir/tree/main/docs/examples

Or browse the local ``docs/examples/`` directory.