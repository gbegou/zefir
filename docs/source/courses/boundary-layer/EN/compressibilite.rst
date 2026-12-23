Compressibility and thermal effects
===================================

Effect of the Mach number
-------------------------

The Mach number at the edge of the boundary layer is

.. math::

   M_e = \frac{u_e}{\sqrt{\gamma r_g T_e}}

with, for air, :math:`r_g = 287.05` J/K/kg and :math:`\gamma = 1.4`.

- **Thickness.** When :math:`M_e` increases, the fluid heats up, its density drops and
  :math:`\delta` increases. In hypersonic flow, :math:`Re_x` is also often lower.
- **Friction.** It is corrected by a **compressibility function** :math:`f_c`, generally
  below 1:

  .. math::
     :label: bl-fc

     C_f = f_c\,C_{f_i}

  where :math:`C_{f_i}` is the incompressible friction coefficient.

.. figure:: /_static/figures/couche-limite/fonction_compressibilite.en.png
   :width: 70%
   :alt: Compressibility function against the Mach number

   Compressibility function in laminar flow, computed with :eq:`bl-fc-lam`.

Compressible flat plate
~~~~~~~~~~~~~~~~~~~~~~~

At the edge, for :math:`dP/dx = 0`, the Prandtl equations give
:math:`u_e = \text{const}` and :math:`T_e = \text{const}`, hence
:math:`\rho_e = \text{const}`. The von Kármán equation keeps the form
:math:`d\theta/dx = C_f/2`.

Levy-Lees solution
~~~~~~~~~~~~~~~~~~

For information: if :math:`\rho\mu = \text{const}`, the change of variables

.. math::

   &\eta = \frac{u_e}{\sqrt{2\xi}}\int_0^y \rho\,dy, \qquad
   \xi = \int_0^x \rho_e u_e \mu_e\,dx \\
   &\frac{u}{u_e} = f'(\eta), \qquad
   \frac{h_i}{h_{ie}} = g(\eta)

leads to the system

.. math::

   &f''' + f f'' + \beta_H\left(g - f'^2\right) = 0 \\
   &g'' + P_r f g' = (1 - P_r)\,
     \frac{(\gamma - 1)M_e^2}{1 + \frac{\gamma - 1}{2}M_e^2}
     \left( f' f''' + f''^2 \right)

with :math:`f(0) = f'(0) = 0`, :math:`f'(\eta_{max}) = g(\eta_{max}) = 1`, and at the
wall :math:`g(0) = T_w/T_{ie}` or :math:`g'(0) = 0`.

.. figure:: /_static/figures/couche-limite/levy_lees.en.png
   :width: 55%
   :alt: Levy-Lees velocity profiles

   Velocity profiles for :math:`M_e = 2`, adiabatic wall.

Recovery temperature
--------------------

.. admonition:: Recovery temperature
   :class: important

   This is the temperature of the wall when it is adiabatic (:math:`\Phi_w = 0`). It is
   estimated with a recovery factor :math:`r`:

   .. math::
      :label: bl-tf

      T_f = T_e\left( 1 + r\,\frac{\gamma - 1}{2} M_e^2 \right)

   with :math:`r = 0.85` in laminar flow and :math:`r = 0.9` in turbulent flow.

.. admonition:: Example
   :class: tip

   In laminar flow, with :math:`T_e = 200` K: :math:`T_f = 1424` K for :math:`M_e = 6`,
   and :math:`T_f = 276.5` K for :math:`M_e = 1.5`.

The direction of the heat flux depends on how :math:`T_w` compares with :math:`T_f`,
**not with** :math:`T_e`:

- hot wall, :math:`T_w > T_f`: :math:`\Phi_w > 0`, the wall heats the fluid;
- cold wall, :math:`T_w < T_f`: :math:`\Phi_w < 0`, the fluid heats the wall.

.. figure:: /_static/figures/couche-limite/profils_temperature.en.png
   :width: 100%
   :alt: Temperature profiles of a laminar flat plate

   Temperature profiles of a laminar flat plate, computed with :math:`P_r = 1` and
   :math:`\rho\mu = \text{const}` (hence :math:`r = 1`). Left: effect of the Mach
   number. Right: effect of the wall temperature.

Heat flux coefficient
---------------------

The heat flux coefficient, or Stanton number, is defined by

.. math::
   :label: bl-ch

   C_h = \frac{\Phi_w}{\rho_e u_e C_p\,(T_w - T_f)}, \qquad
   \Phi_w = -\lambda_c\left.\frac{\partial T}{\partial y}\right|_{y=0}

where :math:`\Phi_w` is the flux **received by the fluid** and :math:`C_p \simeq 1005`
J/K/kg for air.

.. admonition:: Reynolds analogy
   :class: important

   The heat flux is related to friction:

   .. math::
      :label: bl-analogie

      C_h = s\,\frac{C_f}{2}

   where the Reynolds analogy factor :math:`s` is 1.24. This analogy reaches its limits
   near separation, where friction vanishes but the heat flux does not.

To compute :math:`\Phi_w` when :math:`T_w` is known:

1. compute :math:`C_{f_i}` with the incompressible flat plate relations;
2. deduce :math:`C_f = f_c C_{f_i}`;
3. deduce :math:`C_h = s\,C_f/2`;
4. compute :math:`T_f` with :eq:`bl-tf`;
5. deduce :math:`\Phi_w = \rho_e u_e C_p\,(T_w - T_f)\,C_h`.

Computing the compressibility function
--------------------------------------

The correction relies on the concept of **reference enthalpy**. The incompressible
relation keeps its form, with the fluid properties evaluated at a reference temperature
:math:`T^*`:

.. math::

   \tau_w = \frac{1}{2}\rho^* u_e^2\,
     \frac{0.664}{\sqrt{\rho^* u_e x/\mu(T^*)}}, \qquad
   C_f = \frac{\tau_w}{\frac{1}{2}\rho_e u_e^2}

Since :math:`\partial P/\partial y = 0`, :math:`\rho^*/\rho_e = T_e/T^*` and

.. math::
   :label: bl-fc-lam

   f_{c,lam} = \sqrt{\frac{\rho^*\mu^*}{\rho_e\mu_e}}
     = \left( \frac{\mu^*/\mu_e}{T^*/T_e} \right)^{1/2}

In turbulent flow, with the 1/5 power law and the same reference temperature:

.. math::

   f_{c,tur} = \left( \frac{T^*}{T_e} \right)^{-4/5}
     \left( \frac{\mu^*}{\mu_e} \right)^{1/5}

The reference temperature can be obtained from Monaghan's correlation, and the viscosity
from Sutherland's law:

.. math::

   T^* - T_e &= 0.54\,(T_w - T_e) + 0.16\,(T_f - T_e) \\
   \mu(T) &= \mu_{ref}\left( \frac{T}{T_{ref}} \right)^{3/2}
     \frac{S + T_{ref}}{S + T}

with, for air, :math:`\mu_{ref} = 1.716 \times 10^{-5}` kg/m/s, :math:`T_{ref} = 273.15`
K and :math:`S = 110.4` K.
