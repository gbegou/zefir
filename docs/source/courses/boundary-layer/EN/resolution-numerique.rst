Appendix — Numerical solution of the Blasius equation
=====================================================

This appendix details the two methods used by the program of the chapter
:doc:`plaque-plane`.

Integration of an ordinary differential equation
------------------------------------------------

The function :math:`y'(t, y)` and the initial value :math:`y_0` are known, and we step
from :math:`t_n` to :math:`t_{n+1} = t_n + dt`. The variable :math:`y` can be a vector.

**Euler method.** The slope is evaluated at the beginning of the step:

.. math::

   k_1 = y'(t_n, y_n)\,dt, \qquad y_{n+1} = y_n + k_1

**Second-order Runge-Kutta.** The slope at the middle of the step is used, estimated
from :math:`k_1`:

.. math::

   k_2 = y'\left(t_n + \frac{dt}{2},\, y_n + \frac{k_1}{2}\right)dt,
   \qquad y_{n+1} = y_n + k_2

**Fourth-order Runge-Kutta.** The slope is a weighted average of four evaluations:

.. math::

   k_1 &= y'(t_n, y_n)\,dt \\
   k_2 &= y'\left(t_n + \tfrac{dt}{2},\, y_n + \tfrac{k_1}{2}\right)dt \\
   k_3 &= y'\left(t_n + \tfrac{dt}{2},\, y_n + \tfrac{k_2}{2}\right)dt \\
   k_4 &= y'(t_n + dt,\, y_n + k_3)\,dt \\
   y_{n+1} &= y_n + \frac{1}{6}\left(k_1 + 2k_2 + 2k_3 + k_4\right)

Newton-Raphson method
---------------------

We look for :math:`x` such that :math:`f(x) = 0`. At each iteration, the function is
replaced by its tangent at :math:`x_i` and the root of this line is taken:

.. math::
   :label: bl-newton

   0 = f(x_i) + f'(x_i)(x_{i+1} - x_i)
   \quad\Rightarrow\quad
   x_{i+1} = x_i - \frac{f(x_i)}{f'(x_i)}

We stop when :math:`x_i` no longer changes (:math:`|x_{i+1} - x_i| < \varepsilon_x`),
when :math:`f(x_i)` is close enough to 0 (:math:`|f(x_i)| < \varepsilon_f`), or when a
maximum number of iterations is reached.

**Secant method.** If :math:`f'` is not known, it is replaced by the slope of the line
through the last two computed points:

.. math::

   f'(x_i) \simeq \frac{f(x_i) - f(x_{i-1})}{x_i - x_{i-1}}

**Halley's method.** If :math:`f'` and :math:`f''` are known, the function is
approximated by a polynomial of degree 2:

.. math::

   x_{i+1} = x_i - \frac{2 f(x_i) f'(x_i)}{2 f'(x_i)^2 - f(x_i) f''(x_i)}

Application to the Blasius equation
-----------------------------------

For a given value of :math:`f''(0)`, integrating the equation gives
:math:`f'(\eta_{max})`. We therefore define

.. math::

   g_{NR} : f''(0) \mapsto f'(\eta_{max}) - 1

and look for its root. Its derivative is not known: the secant method is used.

With the ``zefir`` package
--------------------------

The profiles of the course can be computed with ``zefir.boundary_layer``:

.. code-block:: python

   from zefir.boundary_layer import falkner_skan, flat_plate, turbulent_profile

   plate = flat_plate()
   plate.wall_shear          # f''(0) = 0.4696
   plate.velocity([1, 2, 3]) # u/u_e for three values of eta

   profiles = falkner_skan(attached=[0.5, 0, -0.16], reversed_flow=[-0.16])
   profiles["attached", -0.16].velocity(2.0)

   turbulent = turbulent_profile(re_theta=1e4)
   turbulent.y, turbulent.u   # y+ and u+
