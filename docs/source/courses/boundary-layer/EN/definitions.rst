Definitions and orders of magnitude
===================================

.. admonition:: Velocity boundary layer
   :class: important

   Region of the flow close to the wall in which inertia (advection) and viscous effects
   are **of the same order of magnitude**. Its thickness :math:`\delta` is the distance
   to the wall that separates the boundary layer from the outer flow.

The Navier-Stokes equation (see :doc:`/courses/dynamics/FR/index`) reads

.. math::

   \rho \frac{\partial \vec{v}}{\partial t} + \rho\,\overline{\overline{\mathrm{grad}}}\vec{v}\cdot\vec{v}
     = -\vec{\mathrm{grad}} P + \vec{\mathrm{div}}\,\overline{\overline{\sigma_v}}

To compare inertia and viscosity, we keep one representative term of each.

Order of magnitude of advection
-------------------------------

Along a plate of length :math:`L`, the velocity varies by an amount of order
:math:`U_\infty` over a distance of order :math:`L`:

.. math::

   \frac{\partial u}{\partial x} \propto \frac{\Delta u}{\Delta x} \propto \frac{U_\infty}{L}
   \qquad\Rightarrow\qquad
   \rho u \frac{\partial u}{\partial x} \propto \frac{\rho_\infty U_\infty^2}{L}

Order of magnitude of diffusion
-------------------------------

In the normal direction, the velocity goes from 0 to :math:`U_\infty` over the thickness
:math:`\delta`, hence
:math:`\tau_w = \mu \left.\frac{\partial u}{\partial y}\right|_{y=0} \propto \mu_\infty U_\infty / \delta`.
The stress :math:`\tau` vanishes outside the boundary layer:

.. math::

   \frac{\partial}{\partial y}\left( \mu \frac{\partial u}{\partial y} \right) = \frac{\partial \tau}{\partial y}
     \propto \frac{\tau_w}{\delta} \propto \frac{\mu_\infty U_\infty}{\delta^2}

Thickness of the laminar boundary layer
---------------------------------------

Both effects are of the same order of magnitude in the boundary layer:

.. math::

   \frac{\text{advection}}{\text{diffusion}}
     \propto \frac{\rho_\infty U_\infty^2 / L}{\mu_\infty U_\infty / \delta^2}
     \simeq 1

.. admonition:: Laminar boundary layer thickness
   :class: important

   .. math::
      :label: bl-delta-ordre

      \delta \simeq \frac{L}{\sqrt{Re_L}},
      \qquad Re_L = \frac{U_\infty L}{\nu}

Experiments show that :math:`\delta \ll L`: this is the **geometric distortion**. The
boundary layer concept therefore applies when :math:`Re_L \gg 1`.

.. list-table:: Examples of application of :eq:`bl-delta-ordre`
   :header-rows: 1

   * - Case
     - :math:`U` (m/s)
     - :math:`L` (m)
     - :math:`\rho` (kg/m³)
     - :math:`\mu` (Pa.s)
     - :math:`\delta` (mm)
   * - 1. Air at altitude, :math:`M_\infty = 0.7`
     - 210
     - 10
     - 0.45
     - :math:`1.47 \times 10^{-5}`
     - 1.25
   * - 2. Air at ground level, 130 km/h
     - 36
     - 5
     - 1.25
     - :math:`1.85 \times 10^{-5}`
     - 1.43
   * - 3. Sea water, 37 km/h
     - 10.3
     - 70
     - 1025
     - :math:`1.05 \times 10^{-3}`
     - 2.64
   * - 4. Air at ground level, 300 km/h
     - 83
     - 200
     - 1.25
     - :math:`1.85 \times 10^{-5}`
     - 5.97

.. note::

   At these Reynolds numbers, the actual boundary layer is turbulent over almost the
   whole length, and much thicker: see :doc:`turbulente`.

Order of magnitude of the vertical velocity
-------------------------------------------

We introduce dimensionless variables, all of order 1:

.. math::
   :label: bl-adim

   &\overline{x} = \frac{x}{L}, \quad
   \overline{y} = \frac{y}{\delta} = \frac{y}{L}\sqrt{Re_L}, \quad
   \overline{u} = \frac{u}{U_\infty} \\
   &\overline{v} = \frac{v}{v_\infty}, \quad
   \overline{t} = t\,\frac{U_\infty}{L}, \quad
   \overline{\rho} = \frac{\rho}{\rho_\infty}

After division by :math:`\rho_\infty U_\infty / L`, the continuity equation becomes:

.. math::

   \frac{\partial \overline{\rho}}{\partial \overline{t}} + \frac{\partial \overline{\rho}\,\overline{u}}{\partial \overline{x}}
     + \sqrt{Re_L}\,\frac{v_\infty}{U_\infty}\,\frac{\partial \overline{\rho}\,\overline{v}}{\partial \overline{y}} = 0

For this equation not to be trivial, all the terms must be kept, hence
:math:`\sqrt{Re_L}\, v_\infty / U_\infty \simeq 1`:

.. math::
   :label: bl-v-ordre

   v \propto \frac{U_\infty}{\sqrt{Re_L}}

The vertical velocity is :math:`\sqrt{Re_L}` times smaller than the streamwise velocity:
this is the **kinematic distortion**.

Analogy between momentum and heat
---------------------------------

Consider a fluid between two plates a distance :math:`\Delta` apart, steady,
incompressible, without gravity and invariant along :math:`\vec{e}_x` and
:math:`\vec{e}_z`. In one case the plates slide at the velocities :math:`U_1` and
:math:`U_2`; in the other the fluid is at rest and the plates are at the temperatures
:math:`T_1` and :math:`T_2`.

.. list-table::
   :header-rows: 1
   :widths: 24 38 38

   * -
     - Momentum
     - Heat
   * - Equation
     - :math:`\mu\, \dfrac{\partial^2 u}{\partial y^2} = 0`
     - :math:`\lambda_c\, \dfrac{\partial^2 T}{\partial y^2} = 0`
   * - Solution
     - :math:`u = U_1 + (U_2 - U_1)\dfrac{y}{\Delta}`
     - :math:`T = T_1 + (T_2 - T_1)\dfrac{y}{\Delta}`
   * - Wall quantity
     - :math:`\tau_w = \mu \dfrac{U_2 - U_1}{\Delta} = \nu\, \dfrac{\rho U_2 - \rho U_1}{\Delta}`
     - :math:`\Phi_w = -\lambda_c \dfrac{T_2 - T_1}{\Delta} = -a\, \dfrac{\rho h_2 - \rho h_1}{\Delta}`
   * - Transported quantity
     - momentum :math:`\rho u`
     - energy :math:`\rho h`
   * - Diffusivity
     - :math:`\nu = \dfrac{\mu}{\rho}`
     - :math:`a = \dfrac{\lambda_c}{\rho C_p}`

.. admonition:: Prandtl number
   :class: important

   It compares the ability of a fluid to diffuse momentum with its ability to diffuse
   heat:

   .. math::
      :label: bl-prandtl-nombre

      P_r = \frac{\nu}{a} = \frac{\mu C_p}{\lambda_c}

   For air, :math:`P_r = 0.725 \simeq 1`.

Thermal boundary layer
----------------------

The thermal boundary layer is the region close to the wall in which inertia and
**thermal** diffusion are of the same order of magnitude. The same reasoning gives

.. math::
   :label: bl-delta-thermique

   \delta_T \simeq \frac{L}{\sqrt{Pe_L}}, \qquad
   Pe_L = \frac{U_\infty L}{a}
   \qquad\Rightarrow\qquad
   \frac{\delta_T}{\delta} \simeq \frac{1}{\sqrt{P_r}}

where :math:`Pe_L` is the Péclet number. For air, the two boundary layers therefore have
similar thicknesses.
