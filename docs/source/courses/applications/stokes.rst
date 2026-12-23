.. _app-stokes:

Premier problème de Stokes
==========================

Une plaque plane infinie est surmontée d'un fluide au repos. À :math:`t = 0`,
elle est mise en mouvement dans son plan à la vitesse constante :math:`U_p`.

`Page interactive <../../_static/interactive/stokes.html>`_ : profil au cours du temps, changement
de variables, traînée de la plaque. Elle s'ouvre aussi sur téléphone.

Équation
--------

La vitesse est parallèle à la plaque et ne dépend que de :math:`y` et :math:`t`. Il
n'y a pas de gradient de pression, et l'inertie convective est nulle :

.. math::

   \frac{\partial v_x}{\partial t} = \nu\, \frac{\partial^2 v_x}{\partial y^2}
   \qquad
   \begin{cases}
     v_x(y, 0) = 0 \\
     v_x(0, t) = U_p \\
     v_x(y \to \infty, t) = 0
   \end{cases}

C'est une équation de diffusion : la quantité de mouvement diffuse dans le fluide
avec la diffusivité :math:`\nu`.

Changement de variables
-----------------------

On pose

.. math::

   F(\eta) = \frac{v_x}{U_p}, \qquad \eta = \frac{y}{2\sqrt{\nu t}}

Les dérivées deviennent

.. math::

   \frac{\partial v_x}{\partial t} = -U_p\, \frac{\eta}{2t}\, F', \qquad
   \frac{\partial^2 v_x}{\partial y^2} = \frac{U_p}{4 \nu t}\, F''

et l'équation ne contient plus que :math:`\eta` :

.. math::

   F'' + 2 \eta F' = 0, \qquad F(0) = 1, \qquad F(\infty) = 0

L'état initial et la condition à l'infini correspondent tous deux à
:math:`\eta \to \infty` : trois conditions se réduisent à deux.

Solution
--------

.. math::

   F(\eta) = 1 - \frac{2}{\sqrt{\pi}} \int_0^{\eta} e^{-s^2}\, ds = \mathrm{erfc}\,\eta

.. raw:: html

   <video controls muted playsinline style="width: 100%"
          poster="../../_static/figures/applications/probleme_stokes.png"
          src="../../_static/figures/applications/probleme_stokes.mp4"></video>

*Plaque sous de l'eau* (:math:`\nu = 1\ \mathrm{mm^2/s}`) *. À gauche, le profil s'épaissit. À
droite, tous les instants sont sur la même courbe.*

Épaisseur et frottement
-----------------------

:math:`F = 0{,}01` pour :math:`\eta \approx 1{,}82`, d'où

.. math::

   \delta_{99} \approx 3{,}64 \sqrt{\nu t}

Le frottement pariétal se déduit de :math:`F'(0) = -2/\sqrt{\pi}` :

.. math::

   \tau_w = \mu \left. \frac{\partial v_x}{\partial y} \right|_{y=0}
          = - \frac{\mu U_p}{\sqrt{\pi \nu t}}

Il est infini à l'instant initial, puis décroît en :math:`t^{-1/2}`.

Avec zefir
----------

.. code-block:: python

   import numpy as np
   from zefir.viscous import stokes_thickness, stokes_velocity

   nu = 1e-6                                          # eau, m2/s
   y = np.linspace(0, 0.02, 100)                      # m
   v = stokes_velocity(y, t=10, nu=nu, plate_speed=0.1)
   print(stokes_thickness(10, nu))                    # 0,0115 m
