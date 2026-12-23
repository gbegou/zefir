Laminar flat plate: Blasius solution
====================================

Assumptions
-----------

The incompressible laminar flat plate boundary layer corresponds to the case
:math:`\rho = \text{const}` and :math:`dP/dx = 0`, hence :math:`u_e = \text{const}`
according to :eq:`bl-euler-exterieur`. The Prandtl equations become

.. math::
   :label: bl-blasius-systeme

   \frac{\partial u}{\partial x} + \frac{\partial v}{\partial y} = 0, \qquad
   u\frac{\partial u}{\partial x} + v\frac{\partial u}{\partial y} = \nu\frac{\partial^2 u}{\partial y^2}

that is, a system with two unknowns (:math:`u` and :math:`v`) and two variables
(:math:`x` and :math:`y`).

Change of variables
-------------------

**From two unknowns to one.** The stream function :math:`\psi`, such that
:math:`u = \frac{\partial \psi}{\partial y}` and
:math:`v = -\frac{\partial \psi}{\partial x}`, automatically satisfies the continuity
equation.

**From two variables to one.** We set

.. math::
   :label: bl-blasius-variables

   \eta = \frac{y}{\Delta(x)}, \qquad
   \Delta(x) = \frac{\sqrt 2\,x}{\sqrt{Re_x}}, \qquad
   f(\eta) = \frac{\psi}{u_e\,\Delta(x)}

.. admonition:: Blasius equation
   :class: important

   .. math::
      :label: bl-blasius

      f''' + f f'' = 0, \qquad
      f(0) = 0, \quad f'(0) = 0, \quad f'(\eta_{max}) = 1

   with

   .. math::

      \frac{u}{u_e} = f', \qquad
      \frac{v}{u_e}\sqrt{Re_x} = \frac{1}{\sqrt 2}\left(\eta f' - f\right)

.. admonition:: Proof
   :collapsible: closed

   The derivatives of :math:`\eta` and :math:`\Delta` are

   .. math::

      \frac{\partial \eta}{\partial y} = \frac{1}{\Delta}, \qquad
      \frac{\partial \eta}{\partial x} = -\eta\frac{\Delta'}{\Delta}, \qquad
      \Delta\Delta' = \frac{\nu}{u_e}

   The velocities follow:

   .. math::

      u = \frac{\partial}{\partial y}(u_e\Delta f) = u_e f', \qquad
      v = -\frac{\partial}{\partial x}(u_e\Delta f) = u_e\Delta'\left(\eta f' - f\right)

   then the three terms of the momentum equation:

   .. math::

      u\frac{\partial u}{\partial x} &= -u_e^2\,\eta\frac{\Delta'}{\Delta} f' f'' \\
      v\frac{\partial u}{\partial y} &= u_e^2\,\eta\frac{\Delta'}{\Delta} f' f''
                   - u_e^2\frac{\Delta'}{\Delta} f f'' \\
      \nu\frac{\partial^2 u}{\partial y^2} &= \frac{\nu u_e}{\Delta^2} f'''

   Putting them together, :math:`f''' + \dfrac{u_e}{\nu}\Delta\Delta' f f'' = 0`, that
   is :math:`f''' + f f'' = 0`.

The boundary conditions come from the no-slip condition (:math:`u = v = 0` at the wall)
and from the matching with the outer flow (:math:`u = u_e`).

Numerical solution
------------------

A system of first-order differential equations can be integrated from **initial**
conditions (Euler, Runge-Kutta). Two obstacles arise.

1. The equation is of third order. It is replaced by three first-order equations:

   .. math::

      F = \begin{bmatrix} f \\ f' \\ f'' \end{bmatrix}
      \quad\Rightarrow\quad
      F' = \begin{bmatrix} f' \\ f'' \\ -f f'' \end{bmatrix}

2. One of the conditions is given at :math:`\eta_{max}` and not at the wall. We assume
   that :math:`f''(0)` is known, integrate up to :math:`\eta_{max}`, then correct
   :math:`f''(0)` until :math:`f'(\eta_{max}) = 1`. This is the **shooting method**.

Both methods are detailed in an appendix: :doc:`resolution-numerique`.

.. literalinclude:: ../FR/blasius.py
   :language: python
   :caption: blasius.py

The program prints:

.. code-block:: text

   f''(0) = 0.4696  eta_delta = 3.66
   I1 = 1.217  I_theta = 0.4696

Characteristic quantities
-------------------------

Let :math:`\eta_\delta` be the value of :math:`\eta` at the edge, defined here by
:math:`u/u_e = 0.994`, and

.. math::

   I_1 = \int_0^{\eta_\delta} (1 - f')\,d\eta = 1.217, \qquad
   I_\theta = \int_0^{\eta_\delta} f'(1 - f')\,d\eta = 0.4696

The boundary layer quantities follow with :math:`dy = \Delta\,d\eta`:

.. math::

   \tau_w &= \mu u_e \frac{\partial \eta}{\partial y} f''(0)
     = \mu u_e \frac{\sqrt{Re_x}}{\sqrt 2\,x} f''(0) \\
   C_f &= \frac{\sqrt 2\,f''(0)}{\sqrt{Re_x}}, \qquad
   \delta = \eta_\delta\,\Delta, \qquad
   \delta_1 = I_1\,\Delta, \qquad
   \theta = I_\theta\,\Delta

.. admonition:: Incompressible laminar flat plate
   :class: important

   .. math::
      :label: bl-plaque-laminaire

      \delta = 5.2\,\frac{x}{\sqrt{Re_x}}, \quad
      \delta_1 = 1.72\,\frac{x}{\sqrt{Re_x}}, \quad
      \theta = 0.664\,\frac{x}{\sqrt{Re_x}}, \quad
      C_f = \frac{0.664}{\sqrt{Re_x}}

.. note::

   The coefficient of :math:`\delta` depends on the criterion chosen for :math:`u/u_e`:
   :math:`\delta_{0.99} = 4.91\,x/\sqrt{Re_x}`,
   :math:`\delta_{0.995} = 5.27\,x/\sqrt{Re_x}`,
   :math:`\delta_{0.999} = 6.01\,x/\sqrt{Re_x}`.

Since :math:`\eta` is proportional to :math:`y/\delta`, the profile :math:`u/u_e`
depends only on :math:`y/\delta`: the velocity profiles are **self-similar**.
