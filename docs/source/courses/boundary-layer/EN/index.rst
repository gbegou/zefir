.. _boundary-layer:

Chapter 4 — Boundary layer
==========================

This course establishes the boundary layer equations, laminar then turbulent, and the
relations that follow from them. The proofs do not have to be known by heart. The aim is
to:

- know the physical phenomena;
- know that the relations exist, with their assumptions and their limits;
- be able to estimate a friction force or a heat flux from the Mach and Reynolds
  numbers;
- be able to interpret a CFD computation, a test or a visualization.

.. toctree::
   :maxdepth: 2
   :caption: Course

   definitions
   equations-prandtl
   turbulente
   grandeurs-integrales
   plaque-plane
   gradient-pression
   compressibilite
   transition
   exercices

.. toctree::
   :maxdepth: 2
   :caption: Appendices

   resolution-numerique
   equations-rans
   modeles-turbulence

Notation
--------

.. list-table::
   :header-rows: 1
   :widths: 25 75

   * - Symbol
     - Definition
   * - :math:`u, v`
     - streamwise (along :math:`x`) and wall-normal (along :math:`y`) velocities
   * - subscript :math:`e`
     - value at the edge of the boundary layer
   * - subscript :math:`w`
     - value at the wall
   * - :math:`\delta, \delta_T`
     - thicknesses of the velocity and thermal boundary layers
   * - :math:`\delta_1, \theta`
     - displacement and momentum thicknesses
   * - :math:`\tau_w, C_f`
     - wall shear stress, friction coefficient
   * - :math:`\Phi_w, C_h`
     - wall heat flux **received by the fluid**, heat flux coefficient
   * - :math:`h_i`
     - total (stagnation) enthalpy
   * - :math:`u_\tau, u^+, y^+`
     - friction velocity, velocity and wall distance in wall units

References
----------

- J. Cousteix, *Couche limite laminaire*, Cépaduès (in French).
- J. Cousteix, *Turbulence et couche limite*, Cépaduès (in French).
- G. Bégou, *Prévision de la transition laminaire-turbulent dans le code elsA par la
  méthode des paraboles*, PhD thesis (in French), `theses.fr <https://theses.fr>`_.
- M. Drela, *Flight Vehicle Aerodynamics*, MIT Press, 2014.
- M. Van Dyke, *An Album of Fluid Motion*, for the visualizations.
- `Fundamentals of Boundary Layers <https://www.youtube.com/watch?v=wMxK2GtFFq0&t=158s>`_, video.
