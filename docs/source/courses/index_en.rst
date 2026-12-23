.. _course:

Fluid mechanics course
======================

Course by Guillaume Bégou, taught in the engineering programme of ESTACA.

Texts and figures under the `CC BY-NC-ND 4.0
<https://creativecommons.org/licenses/by-nc-nd/4.0/deed.en>`_ licence.


.. toctree::
   :maxdepth: 2
   :caption: Chapters

   boundary-layer/EN/index

The other chapters are available :doc:`in French <index>`.

Notation
--------

.. list-table::
   :header-rows: 1
   :widths: 20 80

   * - Symbol
     - Definition
   * - :math:`\vec{v}`
     - velocity, with components :math:`(v_x, v_y, v_z)` or :math:`(v_r, v_\theta, v_z)`
   * - :math:`\vec{\Omega}`
     - vorticity, :math:`\vec{\Omega} = \tfrac{1}{2}\,\vec{\mathrm{rot}}\,\vec{v}`
   * - :math:`\varphi`
     - velocity potential, :math:`\vec{v} = \vec{\mathrm{grad}}\,\varphi`
   * - :math:`\psi`
     - stream function
   * - :math:`f`
     - complex potential, :math:`f(z) = \varphi + i\psi`
   * - :math:`\Gamma`
     - circulation
   * - :math:`q_v`
     - volume flow rate (source if :math:`q_v > 0`, sink if :math:`q_v < 0`)

.. warning::

   Beware of the vorticity convention: this course sets
   :math:`\vec{\Omega} = \tfrac{1}{2}\vec{\mathrm{rot}}\,\vec{v}`, whereas part of the
   English-language literature calls *vorticity* the curl itself, without the factor
   :math:`1/2`.
