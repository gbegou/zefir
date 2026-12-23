Integral quantities and equations
=================================

Displacement thickness
----------------------

In the boundary layer, the mass flow rate is lower than that of an ideal fluid filling
the same thickness :math:`\delta` at the velocity :math:`u_e`. This deficit is expressed
as a height :math:`\delta_1`:

.. math::

   \dot m = \int_0^\delta \rho u\,dy = \rho_e u_e (\delta - \delta_1)

.. admonition:: Displacement thickness
   :class: important

   .. math::
      :label: bl-delta1

      \delta_1 = \int_0^\delta \left( 1 - \frac{\rho u}{\rho_e u_e} \right) dy

   This is the height by which the wall must be moved, for an ideal fluid, to obtain the
   same mass flow rate as in the boundary layer.

Momentum thickness
------------------

Likewise, for the same mass flow rate, the momentum flow rate is lower than that of an
ideal fluid:

.. math::

   \dot q = \int_0^\delta (\rho u)\,u\,dy
     = \rho_e u_e^2 (\delta - \delta_1 - \theta)

.. admonition:: Momentum thickness
   :class: important

   .. math::
      :label: bl-theta

      \theta = \int_0^\delta \frac{\rho u}{\rho_e u_e}
        \left( 1 - \frac{u}{u_e} \right) dy

   :math:`\delta_1 + \theta` is the height by which the wall must be moved, for an ideal
   fluid, to obtain the same momentum flow rate as in the boundary layer.

.. admonition:: Proof
   :collapsible: closed

   .. math::

      \theta = \int_0^\delta \frac{\rho u}{\rho_e u_e}\,dy
             - \int_0^\delta \frac{\rho u^2}{\rho_e u_e^2}\,dy
        = (\delta - \delta_1)
          - \frac{1}{\rho_e u_e^2}\int_0^\delta \rho u^2\,dy

   hence :math:`\int_0^\delta \rho u^2\,dy = \rho_e u_e^2(\delta - \delta_1 - \theta)`.

Other thicknesses and shape factor
----------------------------------

.. list-table::
   :header-rows: 1
   :widths: 26 44 30

   * - Quantity
     - Definition
     - Meaning
   * - Shape factor
     - :math:`H = \dfrac{\delta_1}{\theta}`
     - shape of the velocity profile
   * - Kinetic energy thickness
     - :math:`\delta_3 = \displaystyle\int_0^\delta \frac{\rho u}{\rho_e u_e}\left(1 - \frac{u^2}{u_e^2}\right)dy`
     - loss of kinetic energy :math:`\rho_e u_e^3\delta_3` (useful for buried engines)
   * - Total enthalpy thickness
     - :math:`\Delta = \displaystyle\int_0^\delta \frac{\rho u}{\rho_e u_e}\left(\frac{h_i}{h_{ie}} - 1\right)dy`
     - excess of total enthalpy :math:`\rho_e u_e h_{ie}\Delta`

The **incompressible** versions :math:`\delta_{1i}`, :math:`\theta_i`, :math:`H_i`,
:math:`\delta_{3i}` and :math:`\Delta_i` are obtained by replacing
:math:`\rho u/(\rho_e u_e)` with :math:`u/u_e`.

Integral continuity equation
----------------------------

The steady continuity equation is integrated between 0 and :math:`\delta(x)`, using
Leibniz's theorem:

.. math::

   \int_0^{\delta(x)} \frac{\partial f}{\partial x}\,dy
     = \frac{d}{dx}\left( \int_0^{\delta(x)} f\,dy \right)
       - \frac{d\delta}{dx}\,f(x, y = \delta(x))

This gives

.. math::
   :label: bl-continuite-integrale

   \frac{d\dot m}{dx} = \frac{d}{dx}\Big( \rho_e u_e(\delta - \delta_1) \Big)
     = \rho_e u_e \left( \frac{d\delta}{dx} - \frac{v_\delta}{u_e} \right)
     = \rho_e u_e\,C_E

where :math:`C_E` is the entrainment coefficient. The variation of the flow rate in the
boundary layer is the difference between the flow that enters because the edge rises
(:math:`\rho_e u_e\,d\delta`) and the flow that leaves with the vertical velocity
(:math:`\rho_e v_\delta\,dx`).

Von Kármán equation
-------------------

At the edge of the boundary layer, :math:`\rho \to \rho_e` and
:math:`\frac{\partial u}{\partial y} \to 0`, so the momentum equation becomes

.. math::
   :label: bl-euler-exterieur

   \rho_e u_e \frac{du_e}{dx} = -\frac{dP}{dx}

Replacing :math:`dP/dx` and integrating the momentum equation over the thickness of the
boundary layer gives:

.. admonition:: Von Kármán equation
   :class: important

   .. math::
      :label: bl-von-karman

      \frac{d\theta}{dx} + \theta\left( \frac{H + 2}{u_e}\frac{du_e}{dx}
        + \frac{1}{\rho_e}\frac{d\rho_e}{dx} \right) = \frac{C_f}{2}

Coupling Euler and boundary layer
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

If :math:`u_e(x)` and :math:`\rho_e(x)` at the wall are known from an inviscid
computation, and :math:`\theta` and :math:`H` from correlations (Drela, 2014), then
:math:`C_f`, hence :math:`\tau_w` and the viscous force, can be deduced.

The inviscid flow can come from a computation of the Euler equations, a panel method,
the VLM (*Vortex Lattice Method*), Prandtl's lifting line, thin airfoil theory, the
method of characteristics or shock-expansion theory.

In a **strong coupling**, :math:`\delta_1 = H\theta` is computed, added to the walls,
and the process is repeated until convergence. This is the principle of Xfoil (M.
Drela): 2D panel method and von Kármán equation.

Application to a flat plate
~~~~~~~~~~~~~~~~~~~~~~~~~~~

With constant :math:`u_e` and :math:`\rho_e`, :eq:`bl-von-karman` reduces to

.. math::
   :label: bl-von-karman-plaque

   \frac{d\theta}{dx} = \frac{C_f}{2}

The viscous drag of a face of length :math:`L` and depth :math:`l` is therefore

.. math::

   F_{x,v} = \int_0^L \rho_\infty U_\infty^2 \frac{d\theta}{dx}\,l\,dx
     = \rho_\infty U_\infty^2\,\theta(L)\,l
   \qquad\Rightarrow\qquad
   C_x = \frac{F_{x,v}}{\frac{1}{2}\rho_\infty U_\infty^2\,l L}
     = \frac{2\,\theta(L)}{L}

.. admonition:: Example: drag of a NACA 0012 airfoil
   :class: tip

   A NACA 0012 airfoil of chord :math:`L = 1` m is treated as a flat plate, with
   :math:`Re_L = 0.7 \times 10^6`. The airfoil has **two faces**, hence
   :math:`C_x = 4\,\theta(L)/L`:

   - laminar, :math:`\theta = 0.664\,x/\sqrt{Re_x}`: :math:`C_x = 0.0032`;
   - turbulent, :math:`\theta = 0.037\,x/Re_x^{1/5}`: :math:`C_x = 0.0100`.

   The experimental value, 0.009, lies between the two.

Summary of the incompressible flat plate relations
--------------------------------------------------

.. list-table::
   :header-rows: 1

   * - Quantity
     - Laminar (:doc:`plaque-plane`)
     - Turbulent (:doc:`turbulente`)
   * - Thickness
     - :math:`\delta = 5.2\,x\,Re_x^{-1/2}`
     - :math:`\delta = 0.38\,x\,Re_x^{-1/5}`
   * - Displacement thickness
     - :math:`\delta_1 = 1.72\,x\,Re_x^{-1/2}`
     - :math:`\delta_1 = 0.0475\,x\,Re_x^{-1/5}`
   * - Momentum thickness
     - :math:`\theta = 0.664\,x\,Re_x^{-1/2}`
     - :math:`\theta = 0.037\,x\,Re_x^{-1/5}`
   * - Friction coefficient
     - :math:`C_f = 0.664\,Re_x^{-1/2}`
     - :math:`C_f = 0.0592\,Re_x^{-1/5}`
