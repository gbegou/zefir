Prandtl equations
=================

The orders of magnitude of the chapter :doc:`definitions` make it possible to simplify
the Navier-Stokes equations in a 2D **laminar** boundary layer. The variables
:eq:`bl-adim` are completed by

.. math::

   \overline{P} = \frac{P}{\rho_\infty U_\infty^2}, \qquad
   \overline{\mu} = \frac{\mu}{\mu_\infty}, \qquad
   \overline{v} = \frac{v}{U_\infty}\sqrt{Re_L}

Momentum along x
----------------

.. math::

   &\rho\frac{\partial u}{\partial t} + \rho u\frac{\partial u}{\partial x} + \rho v\frac{\partial u}{\partial y} = \\
   &\quad -\frac{\partial P}{\partial x} + \frac{\partial}{\partial y}\left(\mu\frac{\partial u}{\partial y}\right)
       + \frac{\partial}{\partial x}\left(\mu\frac{\partial u}{\partial x}\right)
       + \frac{1}{3}\frac{\partial}{\partial x}\left(\mu\,\mathrm{div}\,\vec{v}\right)

After introducing the dimensionless variables and dividing by
:math:`\rho_\infty U_\infty^2 / L`:

.. math::

   &\overline{\rho}\frac{\partial \overline{u}}{\partial \overline{t}} + \overline{\rho}\,\overline{u}\frac{\partial \overline{u}}{\partial \overline{x}} + \overline{\rho}\,\overline{v}\frac{\partial \overline{u}}{\partial \overline{y}} = \\
   &\quad -\frac{\partial \overline{P}}{\partial \overline{x}} + \frac{\partial}{\partial \overline{y}}\left(\overline{\mu}\frac{\partial \overline{u}}{\partial \overline{y}}\right)
       + \frac{1}{Re_L}\frac{\partial}{\partial \overline{x}}\left(\overline{\mu}\frac{\partial \overline{u}}{\partial \overline{x}}\right)
       + \frac{1}{3}\frac{1}{Re_L}\frac{\partial}{\partial \overline{x}}\left(\overline{\mu}\,\mathrm{div}\,\vec{\overline{v}}\right)

The dimensionless variables and their combinations are of order 1: the terms in
:math:`1/Re_L` are negligible. **Only the diffusion along** :math:`y` **remains**:
momentum diffuses in the direction normal to the wall, like heat under the thin plate
assumption in heat transfer.

Momentum along y
----------------

The same approach, dividing by :math:`\rho_\infty U_\infty^2 \sqrt{Re_L} / L`, gives

.. math::

   &\frac{1}{Re_L}\left( \overline{\rho}\frac{\partial \overline{v}}{\partial \overline{t}} + \overline{\rho}\,\overline{u}\frac{\partial \overline{v}}{\partial \overline{x}}
     + \overline{\rho}\,\overline{v}\frac{\partial \overline{v}}{\partial \overline{y}} \right) = \\
   &\quad -\frac{\partial \overline{P}}{\partial \overline{y}}
       + \frac{1}{Re_L}\frac{\partial}{\partial \overline{y}}\left(\overline{\mu}\frac{\partial \overline{v}}{\partial \overline{y}}\right)
       + \frac{1}{Re_L^2}\frac{\partial}{\partial \overline{x}}\left(\overline{\mu}\frac{\partial \overline{v}}{\partial \overline{x}}\right)
       + \frac{1}{3}\frac{1}{Re_L}\frac{\partial}{\partial \overline{y}}\left(\overline{\mu}\,\mathrm{div}\,\vec{\overline{v}}\right)

Only :math:`\frac{\partial P}{\partial y} = 0` remains: **the pressure is constant
across the boundary layer**, :math:`P = P(t, x)`. It is imposed by the outer flow.

Energy
------

For a calorically perfect gas (:math:`C_p = \text{const}`), :math:`h = C_p T`,
:math:`C_p - C_v = r` and :math:`C_p = \gamma r / (\gamma - 1)`. The enthalpy equation
reads

.. math::

   &\rho\frac{\partial h}{\partial t} + \rho u\frac{\partial h}{\partial x} + \rho v\frac{\partial h}{\partial y} = \\
   &\quad \frac{\partial P}{\partial t} + u\frac{\partial P}{\partial x} + v\frac{\partial P}{\partial y}
       + \frac{\partial}{\partial y}\left(\lambda_c\frac{\partial T}{\partial y}\right)
       + \frac{\partial}{\partial x}\left(\lambda_c\frac{\partial T}{\partial x}\right) + \mu\,\Phi_D

where :math:`\Phi_D` is the dissipation function:

.. math::

   &\Phi_D = \left(\frac{\partial u}{\partial y}\right)^2 + \left(\frac{\partial v}{\partial x}\right)^2
     + 2\frac{\partial u}{\partial y}\frac{\partial v}{\partial x} \\
   &\quad + \frac{4}{3}\left[ \left(\frac{\partial u}{\partial x}\right)^2 + \left(\frac{\partial v}{\partial y}\right)^2
       - \frac{\partial u}{\partial x}\frac{\partial v}{\partial y} \right]

With :math:`\overline{h} = h / (C_p T_\infty)`, :math:`\overline{T} = T/T_\infty` and
:math:`\overline{\lambda_c} = \lambda_c/\lambda_\infty` in addition, the terms in
:math:`1/Re_L` and :math:`1/Re_L^2` are again neglected. What remains is the heat
diffusion along :math:`y` and the dissipation term
:math:`\mu\,(\partial u/\partial y)^2`.

Complete system
---------------

.. admonition:: Prandtl equations (2D laminar boundary layer)
   :class: important

   .. math::
      :label: bl-prandtl

      &\frac{\partial \rho}{\partial t} + \frac{\partial \rho u}{\partial x} + \frac{\partial \rho v}{\partial y} = 0 \\
      &\rho\frac{\partial u}{\partial t} + \rho u\frac{\partial u}{\partial x} + \rho v\frac{\partial u}{\partial y}
        = -\frac{\partial P}{\partial x} + \frac{\partial}{\partial y}\left(\mu\frac{\partial u}{\partial y}\right) \\
      &\frac{\partial P}{\partial y} = 0 \\
      &\rho\frac{\partial h}{\partial t} + \rho u\frac{\partial h}{\partial x} + \rho v\frac{\partial h}{\partial y} = \frac{\partial P}{\partial t} + u\frac{\partial P}{\partial x} \\
      &\qquad + \frac{\partial}{\partial y}\left(\lambda_c\frac{\partial T}{\partial y}\right)
          + \mu\left(\frac{\partial u}{\partial y}\right)^2

The boundary conditions are:

- **at the wall, velocity**: no slip, :math:`u = 0` and :math:`v = 0`, or
  :math:`v = v_w(x) \neq 0` with suction or blowing (the walls of the Onera S2MA wind
  tunnel, in Modane, suck the boundary layer);
- **at the wall, temperature**: either :math:`T_w(x)` is imposed (isothermal wall) and
  :math:`\Phi_w(x)` is deduced, or :math:`\Phi_w(x)` is imposed and :math:`T_w(x)` is
  deduced (:math:`\Phi_w = 0`: adiabatic wall);
- **at the edge of the boundary layer**: matching with an inviscid flow,
  :math:`u = u_e(x)`, :math:`T = T_e(x)`, :math:`\rho = \rho_e(x)` and
  :math:`\frac{\partial u}{\partial y} = \frac{\partial T}{\partial y} = 0`.

Wall friction
-------------

In a 2D boundary layer, the only remaining viscous stress is
:math:`\mu\,\partial u/\partial y`. The viscous force and the friction coefficient
follow:

.. math::
   :label: bl-cf

   &\tau_w = \mu\left.\frac{\partial u}{\partial y}\right|_{y=0}, \qquad
   F_{x,v} = \iint \tau_w\,dS \\
   &C_f = \frac{\tau_w}{\frac{1}{2}\rho_e u_e^2}, \qquad
   Re_x = \frac{u_e x}{\nu_e}

.. admonition:: Example: viscous drag of a laminar flat plate
   :class: tip

   For an incompressible laminar flat plate boundary layer,
   :math:`C_f(x) = 0.664/\sqrt{Re_x}` (derived in the chapter :doc:`plaque-plane`). On
   one face of length :math:`L` and width :math:`l`:

   .. math::

      F_{x,v} = \frac{1}{2}\rho_e u_e^2\, l \int_0^L \frac{0.664}{\sqrt{Re_x}}\,dx
        = \frac{1}{2}\rho_e u_e^2\, l L\, \frac{1.328}{\sqrt{Re_L}}
