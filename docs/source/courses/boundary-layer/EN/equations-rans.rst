Appendix — RANS equations
=========================

Reynolds decomposition
----------------------

Reynolds proposed to study turbulence from a statistical point of view. Each variable is
split into a mean and a fluctuation:

.. math::

   f = \overline{f} + f', \qquad
   \overline{f} = \frac{1}{T}\int_{t_0}^{t_0+T} f(x, t)\,dt

where :math:`T` is large compared with the time scales of turbulence, but small compared
with the other characteristic times (the rotation of a blade, for example).

.. note::

   The formalism is statistical, but turbulence is deterministic: it is chaotic.

The averaging operator satisfies the Reynolds axioms:

- linearity: :math:`\overline{f + g} = \overline{f} + \overline{g}` and
  :math:`\overline{\lambda f} = \lambda\overline{f}`;
- preservation of constants: :math:`\overline{\lambda} = \lambda`;
- commutation with derivatives;
- projection: :math:`\overline{f\,\overline{g}} = \overline{f}\,\overline{g}`.

It follows that :math:`\overline{f'} = 0` and

.. math::
   :label: bl-correlation

   \overline{fg} = \overline{f}\,\overline{g} + \overline{f'g'}

The term :math:`\overline{f'g'}` is called a **correlation**, and
:math:`\overline{f'^2}` an autocorrelation. For an incompressible fluid,
:math:`\mathrm{div}\,\vec{\overline{v}} = 0` and :math:`\mathrm{div}\,\vec{v'} = 0`.

Averaged momentum equation
--------------------------

We start from the incompressible Navier-Stokes equation along :math:`x`, introduce the
decomposition and take the average. The linear terms directly give the same terms
applied to the mean quantities. Only the advection terms, which are **non-linear**,
produce new terms:

.. math::

   \overline{(\overline{u} + u')\frac{\partial (\overline{u} + u')}{\partial x}}
     = \overline{u}\frac{\partial \overline{u}}{\partial x} + \overline{u'\frac{\partial u'}{\partial x}}

and likewise for the other two. The sum of the fluctuation terms can be rewritten as

.. math::

   \overline{u'\frac{\partial u'}{\partial x}} + \overline{v'\frac{\partial u'}{\partial y}} + \overline{w'\frac{\partial u'}{\partial z}}
     = \frac{\partial \overline{u'u'}}{\partial x} + \frac{\partial \overline{u'v'}}{\partial y} + \frac{\partial \overline{u'w'}}{\partial z}
       - \overline{u'\left[ \frac{\partial u'}{\partial x} + \frac{\partial v'}{\partial y} + \frac{\partial w'}{\partial z} \right]}

where the bracket is zero since :math:`\mathrm{div}\,\vec{v'} = 0`. Proceeding in the
same way for the three components:

.. admonition:: RANS equation (incompressible)
   :class: important

   .. math::
      :label: bl-rans

      \rho\frac{\partial \vec{\overline{V}}}{\partial t} + \rho\,\overline{\overline{\mathrm{grad}}}\left(\vec{\overline{V}}\right)\cdot\vec{\overline{V}}
        = -\vec{\mathrm{grad}}\,\overline{P} + \vec{\mathrm{div}}\left( \overline{\overline{\overline{\sigma}_v}} + \overline{\overline{R}} \right)

   where :math:`\overline{\overline{R}}` is the **Reynolds stress tensor**:

   .. math::

      \overline{\overline{R}} = -\rho\begin{bmatrix}
        \overline{u'u'} & \overline{u'v'} & \overline{u'w'} \\
        \overline{u'v'} & \overline{v'v'} & \overline{v'w'} \\
        \overline{u'w'} & \overline{v'w'} & \overline{w'w'}
      \end{bmatrix}

Closure problem
---------------

The tensor :math:`\overline{\overline{R}}` cannot be expressed in terms of the mean
flow. As it is symmetric, **6 unknowns have been added without any new equation**: it
must be modelled (see :doc:`modeles-turbulence`).

The mean turbulent kinetic energy is defined by

.. math::
   :label: bl-kt

   k_t = \frac{1}{2}\left( \overline{u'^2} + \overline{v'^2} + \overline{w'^2} \right)
   \qquad\Rightarrow\qquad
   \mathrm{tr}\left(\overline{\overline{R}}\right) = -2\rho k_t
