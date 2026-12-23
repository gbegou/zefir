Exercises
=========

The problems come from mid-term exams. The solutions are folded.

Wind tunnel test section (2023 mid-term)
----------------------------------------

A two-dimensional, incompressible and turbulent flow develops between two plates of
length :math:`L = 5` m, :math:`h_0 = 0.7` m apart at the inlet. The upstream flow is
uniform (:math:`U_0`, :math:`\rho`) and :math:`\nu = 1.5 \times 10^{-5}` m²/s. We give

.. math::

   \delta_1(x) = 0.0475\,\frac{x}{Re_x^{1/5}}

and take :math:`u_e = U_0` to compute :math:`\delta_1`.

1. Show by conservation of the flow rate that
   :math:`u_e(x) = U_0\,\dfrac{h_0}{h(x) - 2\delta_1(x)}`. The symmetry about the
   centreline can be used.
2. Compute :math:`u_e(L)` for two parallel plates and :math:`U_0 = 40` m/s. Comment.
3. Both plates are tilted to ensure :math:`u_e(L) = U_0`. Compute the angle
   :math:`\alpha` of each plate, assuming that the flat plate relations remain valid.
4. With this tilt, compute :math:`u_e(L)` for :math:`U_1 = 10` m/s and :math:`U_2 = 60`
   m/s. Comment.

.. admonition:: Solution
   :collapsible: closed

   1. Over half the height, the flow rate deficit of the boundary layer is
      :math:`\rho u_e\delta_1`:

      .. math::

         U_0\frac{h_0}{2} = u_e(x)\left( \frac{h(x)}{2} - \delta_1(x) \right)

   2. :math:`Re_L = 1.33 \times 10^7`, :math:`\delta_1(L) = 8.9` mm and
      :math:`u_e(L) = 41.0` m/s. The effective section decreases, the flow accelerates
      (+2.6%) and the pressure drops.
   3. We need :math:`h(L) = h_0 + 2\delta_1(L)`, and :math:`h(L) = h_0 + 2L\tan\alpha`,
      hence :math:`\tan\alpha = \delta_1(L)/L` and :math:`\alpha \simeq 0.10°`.
   4. With :math:`h(L) = 0.718` m: for :math:`U_1`, :math:`\delta_1(L) = 11.8` mm and
      :math:`u_e(L) = 10.08` m/s (+0.8%); for :math:`U_2`, :math:`\delta_1(L) = 8.2` mm
      and :math:`u_e(L) = 59.9` m/s (−0.2%). The angle is exact for one velocity only,
      but :math:`\delta_1 \propto U_0^{-1/5}` varies little.

Ground effect of a Formula 1 car (2024-2025 mid-term)
-----------------------------------------------------

The flat floor of a car is treated as a plate of length :math:`L = 3.5` m and width
:math:`l_s`, at a height :math:`h_g = 25` mm above the road. The car drives at
:math:`u_0 = 370` km/h. In relative velocity, the road is treated as a slip line. The
flow is turbulent, with :math:`\delta_1 = 0.0475\,x/Re_x^{1/5}` and
:math:`\nu = 1.5 \times 10^{-5}` m²/s.

1. Show that :math:`u_e(x) = u_0\,\dfrac{h_g}{h_g - \delta_1(x)}`.
2. Give the expression of :math:`P(x)`.
3. The pressure on the other face of the plate is :math:`P_0`. Give the expression of
   the resultant :math:`F_p` of the pressure forces. In which direction does it act?
4. :math:`P(x)` is replaced by :math:`P_m = \dfrac{P_0 + P(L)}{2}`. Deduce
   :math:`C_L = \dfrac{F_p}{\frac{1}{2}\rho u_0^2 S}`.

.. admonition:: Solution
   :collapsible: closed

   1. Only the plate carries a boundary layer:
      :math:`u_0 h_g = u_e(x)\,(h_g - \delta_1(x))`.
   2. Bernoulli's equation applies outside the boundary layer, then
      :math:`\partial P/\partial y = 0` inside it:

      .. math::

         P(x) = P_0 + \frac{1}{2}\rho u_0^2
           \left[ 1 - \left( \frac{h_g}{h_g - \delta_1(x)} \right)^2 \right]

   3. :math:`F_p = l_s\displaystyle\int_0^L (P_0 - P(x))\,dx`. Since :math:`P(x) < P_0`,
      the force is directed towards the ground (downforce).
   4. .. math::

         C_L = \frac{P_0 - P_m}{\frac{1}{2}\rho u_0^2}
           = \frac{1}{2}\left[ \left( \frac{h_g}{h_g - \delta_1(L)} \right)^2
             - 1 \right]

      With :math:`Re_L = 2.4 \times 10^7`, :math:`\delta_1(L) = 5.6` mm and
      :math:`u_e(L) = 132` m/s, :math:`C_L \simeq 0.33`.

Dragster spoiler (2021-2022 mid-term)
-------------------------------------

A spoiler is treated as a turbulent flat plate of length :math:`L = 80` cm. The velocity
is :math:`u_e = 500` km/h, the wall is at the ambient temperature
:math:`T_w = T_e = 300` K and the pressure is :math:`P = 10^5` Pa. We give
:math:`r_g = 287.05` J/K/kg, :math:`\gamma = 1.4`, :math:`C_p = 1004.6` J/K/kg and
:math:`\nu = 1.5 \times 10^{-5}` m²/s.

1. Compute :math:`M_e` and :math:`\rho_e`.
2. Compute :math:`T_f` (:math:`r = 0.9`).
3. Compute :math:`C_f(L)` (:math:`f_c = 0.998`).
4. Deduce :math:`\Phi_w(L)` (:math:`s = 1.24`).
5. Compute the drag of one face per unit span.

.. admonition:: Solution
   :collapsible: closed

   1. :math:`M_e = 0.4` and :math:`\rho_e = P/(r_g T_e) = 1.16` kg/m³.
   2. :math:`T_f = 308.6` K.
   3. :math:`Re_L = 7.41 \times 10^6` and :math:`C_f = 2.50 \times 10^{-3}`.
   4. :math:`\Phi_w = s\dfrac{C_f}{2}\rho_e u_e C_p (T_w - T_f) = -2.16` kW/m²: the
      fluid heats the wall, although :math:`T_w = T_e`.
   5. With :math:`C_f/2 = f_c\,d\theta_i/dx`, the drag is
      :math:`f_c\rho_e u_e^2\theta_i(L) = 28` N/m.

Cooled plate in a hypersonic wind tunnel (2023-2024 mid-term)
-------------------------------------------------------------

A wind tunnel runs at :math:`M_e = 6`, :math:`T_i = 700` K and :math:`P_i = 20` bar. A
laminar flat plate is cooled with nitrogen, with :math:`\Phi_w = -10` kW/m² at
:math:`x = 0.1` m. We give :math:`\nu = 1.13 \times 10^{-4}` m²/s, :math:`r = 0.85`,
:math:`f_c = 0.975`, :math:`s = 1.24` and the same air properties as in the previous
exercise.

1. Determine the static temperature, the static pressure and the density.
2. Compute :math:`u_e` and :math:`Re_x` at :math:`x = 0.1` m.
3. Compute :math:`T_f`, then :math:`C_h`.
4. Deduce :math:`T_w` and :math:`T_w/T_f`.

.. admonition:: Solution
   :collapsible: closed

   1. :math:`T_e = T_i\left(1 + \frac{\gamma-1}{2}M_e^2\right)^{-1} = 85.4` K,
      :math:`P = 1267` Pa and :math:`\rho_e = 0.052` kg/m³.
   2. :math:`u_e = 1111` m/s and :math:`Re_x = 9.83 \times 10^5`.
   3. :math:`T_f = 608` K, :math:`C_f = 6.53 \times 10^{-4}` and
      :math:`C_h = 4.05 \times 10^{-4}`.
   4. :math:`T_w - T_f = \dfrac{\Phi_w}{\rho_e u_e C_p C_h} = -428` K, hence
      :math:`T_w = 180` K and :math:`T_w/T_f = 0.3`.

Hypersonic missile: preparing a CFD computation (2024-2025 mid-term)
--------------------------------------------------------------------

.. figure:: /_static/figures/couche-limite/missile.en.png
   :width: 60%
   :alt: Missile of length 4 m at Mach 4

The missile is treated as a turbulent flat plate of length :math:`L = 4` m, with
:math:`M = 4`, :math:`T_e = 200` K, :math:`\rho = 0.41` kg/m³ and
:math:`\nu = 3.4 \times 10^{-5}` m²/s.

1. Compute the wall temperature without a regulation system. Conclude on the need for
   cooling or heating, and suggest a solution.
2. Compute :math:`C_f(L)` with :math:`f_c = 0.64` (wall at 400 K).
3. We impose :math:`T_w = 400` K. Compute :math:`C_h`, then :math:`\Phi_w(L)`.
4. Determine the height :math:`y_1` of the first cell for :math:`y^+ = 0.2`.

.. admonition:: Solution
   :collapsible: closed

   1. Without heat flux, the wall is at :math:`T_f = 776` K (:math:`r = 0.9`). It must
      be cooled, for example by circulating the fuel behind the wall.
   2. :math:`u_e = 1134` m/s, :math:`Re_L = 1.33 \times 10^8` and
      :math:`C_f(L) = 0.90 \times 10^{-3}`.
   3. With :math:`s = 1.24`, :math:`C_h = 5.6 \times 10^{-4}` and :math:`\Phi_w = -98`
      kW/m². The wall receives heat from the fluid, which must be removed.
   4. :math:`u_\tau = u_e\sqrt{C_f/2} = 24.0` m/s and :math:`y_1 = y^+\nu/u_\tau = 0.28`
      µm.

Drag of a hydrofoil (2024-2025 mid-term)
----------------------------------------

A plate of length :math:`L = 20` cm and width :math:`H = 6` m moves in water at
:math:`u_e = 30` knots (1 knot = 1.85 km/h), with :math:`\rho = 1030` kg/m³ and
:math:`\nu = 1.3 \times 10^{-6}` m²/s. The boundary layer is laminar up to
:math:`x_{tr}`, then turbulent. The turbulent part is described by a boundary layer that
would start at a virtual origin; :math:`\overline{x}` denotes the distance to this
point, and

.. math::

   \theta_{tur}(\overline{x}) = k_{3}\,\frac{\overline{x}}{Re_{\overline{x}}^{s_0}}, \qquad
   k_3 = 0.037, \quad s_0 = 1/5

1. Simplify the von Kármán equation, then justify the continuity of :math:`\theta` at
   the transition point.
2. Transition occurs at :math:`Re_{x_{tr}} = 500\,000`. Deduce :math:`x_{tr}`, then
   :math:`\theta_{tr}`.
3. Compute the drag :math:`T_1` of the laminar part.
4. Show that
   :math:`\overline{x}_{tr} = \left( \dfrac{\theta_{tr}}{k_3}\left(\dfrac{u_e}{\nu}\right)^{s_0} \right)^{\frac{1}{1 - s_0}}`.
5. Compute :math:`\overline{x}_{tr}` and the position :math:`\overline{x}_L` of the end
   of the plate.
6. Show that the drag of the turbulent part is
   :math:`T_2 = 2\rho u_e^2 H\,(\theta(\overline{x}_L) - \theta_{tr})` and compute it.
7. Compare the total drag with the fully turbulent case.

.. admonition:: Solution
   :collapsible: closed

   1. :math:`d\theta/dx = C_f/2`. A jump in :math:`\theta` would give an infinite
      friction at :math:`x_{tr}`.
   2. :math:`u_e = 15.4` m/s, :math:`x_{tr} = 4.2` cm and
      :math:`\theta_{tr} = 0.664\,x_{tr}/\sqrt{Re_{x_{tr}}} = 3.96 \times 10^{-5}` m.
   3. On both faces, :math:`T_1 = 2\rho u_e^2 H\theta_{tr} = 116` N.
   4. We invert
      :math:`\theta_{tr} = k_3\,\overline{x}_{tr}\,(u_e\overline{x}_{tr}/\nu)^{-s_0}`.
   5. :math:`\overline{x}_{tr} = 1.14` cm and
      :math:`\overline{x}_L = \overline{x}_{tr} + L - x_{tr} = 16.9` cm.
   6. We integrate :math:`\tau_w = \rho u_e^2\,d\theta/dx` between
      :math:`\overline{x}_{tr}` and :math:`\overline{x}_L`, on both faces. With
      :math:`\theta(\overline{x}_L) = 3.44 \times 10^{-4}` m, :math:`T_2 = 893` N.
   7. :math:`T_1 + T_2 = 1009` N, against 1154 N when fully turbulent, which is 14%
      more.
