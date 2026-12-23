Effects of the pressure gradient
================================

Acceleration and deceleration
-----------------------------

According to :eq:`bl-euler-exterieur`, the pressure gradient and the acceleration of the
outer flow have opposite signs:

- :math:`dP/dx < 0`: the outer flow accelerates, the pressure gradient is
  **favourable**;
- :math:`dP/dx > 0`: the outer flow decelerates, the pressure gradient is **adverse**.

On a fluid element :math:`dx\,dy` of unit depth, the pressure and viscous forces read

.. math::

   \vec{F}_{press} = -\frac{dP}{dx}\,dx\,dy\,\vec{e}_x, \qquad
   \vec{F}_{visc} = \frac{\partial \tau}{\partial y}\,dx\,dy\,\vec{e}_x

Separation
----------

With a positive pressure gradient, the velocity near the wall becomes lower and lower:
fluid particles have less inertia to overcome the pressure forces. If the gradient is
strong enough, the streamwise velocity becomes negative near the wall. This is the
**separation** of the boundary layer, with a reversed flow.

.. figure:: /_static/figures/couche-limite/decollement.en.png
   :width: 90%
   :alt: Evolution of the velocity profiles up to separation

   Evolution of the velocity profile along the wall. At the separation point,
   :math:`(\partial u/\partial y)_{y=0} = 0`.

The friction coefficient decreases, vanishes at the separation point, then becomes
negative in the separated region. Two scenarios are possible:

- the flow separates completely, which leads for example to the stall of a wing;
- the pressure gradient decreases or the boundary layer undergoes transition, and it
  **reattaches**: the separated region forms a bubble.

.. figure:: /_static/figures/couche-limite/bulbe.en.png
   :width: 100%
   :alt: Laminar separation bubble

   Separation bubble with transition and turbulent reattachment.

Suction and blowing
-------------------

With a normal velocity imposed at the wall, :math:`v_w \neq 0`, the momentum equation at
the wall reads, in incompressible flow:

.. math::

   \mu\left.\frac{\partial^2 u}{\partial y^2}\right|_{y=0}
     = \frac{dP}{dx} + \rho v_w\left.\frac{\partial u}{\partial y}\right|_{y=0}

.. list-table::
   :header-rows: 1

   * -
     - Suction (:math:`v_w < 0`)
     - Blowing (:math:`v_w > 0`)
   * - Acts like
     - :math:`dP/dx < 0`
     - :math:`dP/dx > 0`
   * - Velocity profile
     - fuller
     - inflection point
   * - :math:`\delta` and :math:`C_f`
     - :math:`\delta` decreases, :math:`C_f` increases
     - :math:`\delta` increases, :math:`C_f` decreases
   * - Separation and transition
     - delayed
     - promoted
   * - Example
     - walls of the S2MA wind tunnel
     - thermal protection of a wall

.. figure:: /_static/figures/couche-limite/aspiration_soufflage.en.png
   :width: 60%
   :alt: Velocity profiles with suction and blowing

   Laminar flat plate with :math:`v_w \propto 1/\sqrt x`.

Falkner-Skan and Hartree solutions
----------------------------------

Self-similar solutions extend to an outer velocity of the form

.. math::
   :label: bl-falkner-skan-ue

   u_e(x) = k\,x^m, \qquad m = \frac{\beta_H}{2 - \beta_H}

where :math:`\beta_H` is the Hartree parameter. This is the velocity at the wall of a
wedge of angle :math:`\pi\beta_H`. The corresponding pressure gradient is not constant:

.. math::

   \frac{dP}{dx} = -\rho_e u_e\frac{du_e}{dx} = -m\,k^2\rho_e\,x^{2m-1}

.. figure:: /_static/figures/couche-limite/diedres.en.png
   :width: 60%
   :alt: Flows over a wedge according to the value of beta_H

   Geometries corresponding to the values of :math:`\beta_H`.

.. admonition:: From the wedge to the outer velocity law
   :collapsible: closed

   The outer flow is that of an ideal, incompressible and irrotational fluid:
   :math:`\Delta\psi = 0`, with
   :math:`u_r = \dfrac{1}{r}\frac{\partial \psi}{\partial \theta}` and
   :math:`u_\theta = -\frac{\partial \psi}{\partial r}`.

   .. figure:: /_static/figures/couche-limite/secteur_diedre.en.png
      :width: 60%
      :alt: Angular sector between the wall of the wedge and the upstream axis

   The domain is the sector between the wall (:math:`\theta = 0`) and the upstream axis
   (:math:`\theta = \alpha`), with :math:`\alpha = \pi - \pi\beta_H/2` and
   :math:`\psi = 0` on both lines. The wedge is infinite: there is no characteristic
   length, and the solution is a power of :math:`r`:

   .. math::

      \psi = A\,r^n\sin(n\theta), \qquad
      \sin(n\alpha) = 0 \;\Rightarrow\;
      n = \frac{\pi}{\alpha} = \frac{2}{2 - \beta_H}

   At the wall, :math:`r = x` and

   .. math::

      u_e(x) = A\,n\,x^{n-1} = k\,x^m, \qquad
      m = n - 1 = \frac{\beta_H}{2 - \beta_H}

.. admonition:: Falkner-Skan equation
   :class: important

   .. math::
      :label: bl-falkner-skan

      f''' + f f'' + \beta_H\left(1 - f'^2\right) = 0, \qquad
      \eta = \frac{y}{\Delta(x)}, \quad
      \Delta(x) = \sqrt{\frac{2}{m+1}}\,\frac{x}{\sqrt{Re_x}}

   with the same boundary conditions as :eq:`bl-blasius`.

.. figure:: /_static/figures/couche-limite/falkner_skan.en.png
   :width: 60%
   :alt: Falkner-Skan velocity profiles

   Velocity profiles for several :math:`\beta_H`. After Cousteix.

- Friction, and therefore :math:`f''(0)`, increases with :math:`\beta_H`, that is when
  the flow is accelerated.
- For :math:`-0.1988 < \beta_H < 0`, two solutions exist: an attached one and a
  separated one (Stewartson).
- For :math:`\beta_H = -0.1988`, friction is zero: this is the laminar separation limit.
- Beyond :math:`\beta_H = 1`, there is no longer an interpretation as a wedge.

.. list-table:: Special cases
   :header-rows: 1

   * -
     - Flat plate (Blasius)
     - Stagnation point (Hiemenz)
   * - Parameters
     - :math:`\beta_H = 0`, :math:`m = 0`
     - :math:`\beta_H = 1`, :math:`m = 1`
   * - :math:`u_e`
     - :math:`k = \text{const}`
     - :math:`k\,x`
   * - :math:`f''(0)`
     - 0.4696
     - 1.2326
   * - :math:`\eta_\delta`
     - 3.67
     - 3.139
   * - :math:`I_1`, :math:`I_\theta`
     - 1.217 and 0.4696
     - 0.6478 and 0.2921
   * - :math:`\delta`
     - :math:`5.2\,x/\sqrt{Re_x}`
     - :math:`3.139\sqrt{\nu/k}`
   * - :math:`\delta_1`
     - :math:`1.72\,x/\sqrt{Re_x}`
     - :math:`0.6478\sqrt{\nu/k}`
   * - :math:`\theta`
     - :math:`0.664\,x/\sqrt{Re_x}`
     - :math:`0.2921\sqrt{\nu/k}`
   * - :math:`C_f`
     - :math:`0.664/\sqrt{Re_x}`
     - :math:`\dfrac{2.465}{x}\sqrt{\nu/k}`

At the stagnation point, the thickness of the boundary layer is constant.
