Laminar-turbulent transition
============================

Mechanisms
----------

A laminar boundary layer becomes turbulent when perturbations of the flow are amplified
in it. Several scenarios exist, depending on the flow:

- **Tollmien-Schlichting** waves, in low-speed 2D flow;
- **crossflow** instabilities, on swept walls;
- **Mack modes**, at high speed.

Effects in hypersonic flow
--------------------------

The state of the boundary layer changes the quantities that matter to the engineer:

.. list-table::
   :header-rows: 1

   * - State of the boundary layer
     - Heat flux
     - Separation
   * - Laminar
     - low
     - large
   * - Transitional
     - maximum
     - variable, unsteady
   * - Turbulent
     - high
     - minimal or absent

.. figure:: /_static/figures/couche-limite/flux_transition.en.png
   :width: 60%
   :alt: Evolution of the wall heat flux during transition

   Evolution of the wall heat flux along a boundary layer undergoing transition.

All three states can be met on a single trajectory. Transition causes:

- a heat flux **overshoot**, hence a risk for the thermal protections;
- a change in **separation**, hence in the aerodynamic coefficients, the stability, the
  efficiency of the control surfaces and the manoeuvrability.

The uncertainty on the position of transition requires margins on the thermal
protections, the stability and the control surfaces.

Ground tests predict this position poorly: the noise of a wind tunnel is not
representative of flight, and matching the Mach and Reynolds numbers is not enough.
Computations have the same limit, because they need the external perturbations as an
input.

Triggering by roughness
-----------------------

A laminar boundary layer separates easily. On the ramps of a ramjet air intake, the
interaction between a shock wave and a laminar boundary layer promotes buzz. Transition
can therefore be **triggered** on purpose with isolated or distributed roughness.

Its height :math:`k` is sized with a roughness Reynolds number:

.. math::
   :label: bl-rekk

   Re_{kk} = \frac{k\,u(k)}{\nu}

Two difficulties arise: choosing the critical value of :math:`Re_{kk}`, and knowing the
profile :math:`u(y)`.

.. admonition:: Example: sizing a roughness element (2021-2022 mid-term)
   :class: tip

   We look for :math:`k` such that :math:`Re_{kk} = 400`, with :math:`\delta = 2.25` mm,
   :math:`u_e = 40` m/s and :math:`\nu = 1.5 \times 10^{-5}` m²/s. The laminar profile
   is approximated by
   :math:`\dfrac{u}{u_e} = 2\dfrac{y}{\delta} - \left(\dfrac{y}{\delta}\right)^2`.

   1. Show that :math:`k` is a solution of

      .. math::

         a_0 = Re_{kk}\,\frac{\nu}{u_e\delta}
           = 2\left(\frac{k}{\delta}\right)^2 - \left(\frac{k}{\delta}\right)^3

      and give the value of :math:`a_0`.
   2. The roots of the polynomial :math:`-x^3 + 2x^2 - a_0` are :math:`-0.175`,
      :math:`0.19` and :math:`1.98`. Which one should be chosen? Deduce :math:`k`.

.. admonition:: Solution
   :collapsible: closed

   1. At :math:`y = k`,

      .. math::

         Re_{kk} = \frac{u_e k}{\nu}
           \left[ 2\frac{k}{\delta} - \left(\frac{k}{\delta}\right)^2 \right]

      Multiplying by :math:`\nu/(u_e\delta)` gives the requested equation, with
      :math:`a_0 = 0.067`.
   2. The profile is valid only inside the boundary layer, hence
      :math:`0 < k/\delta < 1`: :math:`k/\delta = 0.19` and :math:`k = 0.43` mm.
