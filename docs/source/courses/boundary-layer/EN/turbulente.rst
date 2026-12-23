Turbulent boundary layer
========================

Phenomenology
-------------

Turbulence is a property **of the flow**, not of the fluid. A turbulent flow contains
vortical structures of very different scales. Visualizations are available for `a flat
plate boundary layer <https://www.youtube.com/watch?v=e1TbkLIDWys>`_ and for `a vortex
interaction <https://www.youtube.com/watch?v=EVbdbVhzcM4>`_.

Energy spectrum
~~~~~~~~~~~~~~~

For each scale :math:`l`, or its inverse the wavenumber :math:`\kappa = l^{-1}`, the
energy :math:`E(\kappa)` of the associated structures can be summed. The turbulent
kinetic energy is then

.. math::

   k = \int E(\kappa)\,d\kappa

.. note::

   Computing the spectrum requires a Fourier decomposition and correlations. The
   definition given here conveys the idea of what it represents.

The spectrum is interpreted as an **energy cascade** (Richardson, Kolmogorov):

- the largest structures extract energy from the mean flow;
- the energy is transferred to smaller and smaller structures, with
  :math:`E(\kappa) = C\,\varepsilon^{2/3}\kappa^{-5/3}`;
- the smallest structures, at the Kolmogorov scale :math:`\kappa = 1/\eta`, dissipate it
  through viscosity with a dissipation rate :math:`\varepsilon`.

Effects on the boundary layer
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

- The largest structures are near the edge of the boundary layer, the smallest ones near
  the wall.
- Turbulence homogenizes the flow: the mean velocity profile is flatter, with a higher
  velocity near the wall and a higher velocity gradient at the wall than in laminar
  flow.
- The higher inertia near the wall makes the turbulent boundary layer more resistant to
  separation.

.. figure:: /_static/figures/couche-limite/canal_turbulent.en.png
   :width: 80%
   :alt: Instantaneous and mean velocity in a channel

   Instantaneous and mean velocity in a turbulent channel flow.

The Prandtl equations :eq:`bl-prandtl` are no longer valid, because the scales of the
phenomena are no longer the same.

Turbulent boundary layer equations
----------------------------------

We start from the incompressible 2D RANS equations, which describe the mean flow (see
:doc:`equations-rans`). Experiments give the scales :math:`l_t` and :math:`u_t` of the
large structures:

- :math:`\delta \propto L / Re_L^{1/5}`: the layer thickens faster than in laminar flow,
  because turbulent mixing carries momentum further than viscosity does;
- :math:`l_t \propto \delta`: the largest structures fill the whole thickness of the
  boundary layer;
- :math:`u_t \propto u_\tau = \sqrt{\tau_w/\rho}`: the turbulent agitation is set by the
  wall friction, that is a few per cent of the outer velocity;
- :math:`l_t/u_t \simeq L/U_\infty`: a large structure evolves as slowly as the boundary
  layer, turbulence keeps the memory of the upstream flow;
- :math:`\overline{u'^2} \propto \overline{v'^2} \propto -\overline{u'v'}`: the
  fluctuations are of the same order in all directions, and correlated.

.. admonition:: Turbulent boundary layer equations (2D, incompressible)
   :class: important

   .. math::
      :label: bl-turbulente

      &\frac{\partial \overline{u}}{\partial x} + \frac{\partial \overline{v}}{\partial y} = 0 \\
      &\rho\overline{u}\frac{\partial \overline{u}}{\partial x} + \rho\overline{v}\frac{\partial \overline{u}}{\partial y}
        = -\frac{d\overline{P}}{dx} + \frac{\partial}{\partial y}\left( \mu\frac{\partial \overline{u}}{\partial y} - \rho\overline{u'v'} \right) \\
      &\frac{\partial \overline{P}}{\partial y} = 0

Sign of the correlation u'v'
~~~~~~~~~~~~~~~~~~~~~~~~~~~~

A fluid particle moving away from the wall (:math:`v' > 0`) comes from a slower region:
:math:`u' = u - \overline{u} < 0`. A particle moving towards the wall (:math:`v' < 0`)
comes from a faster region: :math:`u' > 0`. In both cases

.. math::

   -\overline{u'v'} > 0

The term :math:`-\rho\overline{u'v'}` therefore has the same sign as the viscous stress:
**turbulence affects the mean flow in the same way as viscosity**. This is the idea of
the Boussinesq hypothesis (see :doc:`modeles-turbulence`).

Velocity profile
----------------

.. admonition:: Wall units
   :class: important

   .. math::
      :label: bl-uplus

      u_\tau = \sqrt{\frac{\tau_w}{\rho}}, \qquad
      \tau_w = \mu\left.\frac{\partial \overline{u}}{\partial y}\right|_{y=0}, \qquad
      u^+ = \frac{\overline{u}}{u_\tau}, \qquad
      y^+ = \frac{y\,u_\tau}{\nu}

**Viscous sublayer.** Very close to the wall, viscosity dominates turbulence, inertia
and pressure. The momentum equation reduces to

.. math::

   &\frac{\partial}{\partial y}\left(\mu\frac{\partial \overline{u}}{\partial y}\right) = 0
   \quad\Rightarrow\quad
   \mu\frac{\partial \overline{u}}{\partial y} = \tau_w(x) \\
   &\quad\Rightarrow\quad
   \overline{u} = \frac{\tau_w}{\mu}\,y = \frac{u_\tau^2}{\nu}\,y

that is, in wall units, :math:`u^+ = y^+`.

**Log layer.** Further up, a dimensional analysis shows that

.. math::

   \frac{\partial \overline{u}}{\partial y} = \frac{1}{\kappa}\frac{u_\tau}{y}
   \quad\Rightarrow\quad
   \frac{\partial u^+}{\partial y^+} = \frac{1}{\kappa\,y^+}
   \quad\Rightarrow\quad
   u^+ = \frac{1}{\kappa}\ln y^+ + C

where :math:`\kappa = 0.41` is the von Kármán constant. This region links the inner and
the outer regions.

**Outer layer.** Far from the wall, the profile follows a wake law:

.. math::

   \frac{\overline{u} - u_e}{u_\tau} = f\left(\frac{y}{\delta}\right)

.. figure:: /_static/figures/couche-limite/profil_uplus.en.png
   :width: 70%
   :alt: Velocity profile u+ against y+

   Velocity profile of a turbulent boundary layer in wall units.

Consequence for CFD computations
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

A turbulence model must represent these three regions correctly. There are two ways to
treat the wall:

- **"low-Reynolds" models**: the viscous sublayer is meshed, with :math:`y^+ = 1` in the
  first cell and 20 to 30 points in the boundary layer. :math:`C_f` is deduced from the
  computation;
- **"high-Reynolds" models**: :math:`C_f` and the velocity in the first cell come from a
  wall law, with :math:`y^+ \simeq 100`. The law must not be used outside its range of
  validity.

Flat plate relations
--------------------

Unlike the laminar case, there is no exact analytical solution: correlations are used.

.. admonition:: Incompressible turbulent flat plate
   :class: important

   For :math:`5 \times 10^5 < Re_x < 10^7`:

   .. math::
      :label: bl-plaque-turbulente

      \delta = 0.38\,\frac{x}{Re_x^{1/5}}, \qquad
      C_f = \frac{0.0592}{Re_x^{1/5}}

The velocity profiles can be approximated by

.. math::

   &\text{laminaire :}\quad
   \frac{u}{u_e} \simeq 2\frac{y}{\delta} - 2\left(\frac{y}{\delta}\right)^3
     + \left(\frac{y}{\delta}\right)^4 \\
   &\text{turbulent :}\quad
   \frac{\overline{u}}{\overline{u_e}} \simeq \left(\frac{y}{\delta}\right)^{1/7}

.. warning::

   These approximations must not be used to estimate friction: the 1/7 power profile has
   an infinite slope at the wall.

.. list-table:: Boundary layer thickness at :math:`x = L`, laminar and turbulent
   :header-rows: 1

   * - Case
     - :math:`U` (m/s)
     - :math:`L` (m)
     - :math:`Re_L`
     - laminar :math:`\delta`
     - turbulent :math:`\delta`
   * - 1
     - 210
     - 10
     - :math:`6.4 \times 10^7`
     - 1.25 mm
     - 10.4 cm
   * - 2
     - 36
     - 5
     - :math:`1.2 \times 10^7`
     - 1.43 mm
     - 7.3 cm
   * - 3
     - 10.3
     - 70
     - :math:`7.0 \times 10^8`
     - 2.64 mm
     - 45 cm
   * - 4
     - 83
     - 200
     - :math:`1.1 \times 10^9`
     - 5.97 mm
     - 1.2 m

For :math:`Re_L > 10^7`, the 1/5 power law is outside its range of validity: only the
order of magnitude is meaningful.

Height of the first cell
~~~~~~~~~~~~~~~~~~~~~~~~

We look for :math:`y_1` such that :math:`y^+ = 1` at :math:`x = L`. We compute
successively :math:`Re_L`, :math:`C_f` with :eq:`bl-plaque-turbulente`,
:math:`u_\tau = u_e\sqrt{C_f/2}`, then :math:`y_1 = y^+\nu/u_\tau`.

.. list-table::
   :header-rows: 1

   * - :math:`L` (m)
     - :math:`U_\infty` (m/s)
     - :math:`\nu` (m²/s)
     - :math:`C_f`
     - :math:`u_\tau` (m/s)
     - :math:`y_1` (m)
   * - 4
     - 30
     - :math:`1.5 \times 10^{-5}`
     - :math:`2.46 \times 10^{-3}`
     - 1.05
     - :math:`1.42 \times 10^{-5}`
   * - 5
     - 210
     - :math:`3.55 \times 10^{-5}`
     - :math:`1.90 \times 10^{-3}`
     - 6.47
     - :math:`5.49 \times 10^{-6}`
   * - 200
     - 80
     - :math:`1.5 \times 10^{-5}`
     - :math:`9.26 \times 10^{-4}`
     - 1.72
     - :math:`8.71 \times 10^{-6}`

.. note::

   In the last case :math:`Re_L \simeq 10^9`, outside the range of the 1/5 power law.
   Schlichting's correlation gives :math:`C_f \simeq 1.4 \times 10^{-3}` and
   :math:`y_1 \simeq 7 \times 10^{-6}` m.

Summary
-------

- Turbulent flows are multi-scale and unsteady. Solving them directly is possible, but
  too expensive for industrial applications.
- We focus on the mean flow (RANS equations), at the cost of a closure problem: the
  Reynolds stress tensor must be modelled.
- The velocity profile comprises a viscous sublayer, a log region and an outer region.
- The mesh must be consistent with the wall treatment: :math:`y^+` must be checked in
  the first cell.
