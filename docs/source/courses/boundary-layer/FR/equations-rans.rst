Annexe — Équations RANS
=======================

Décomposition de Reynolds
-------------------------

Reynolds a proposé d'étudier la turbulence d'un point de vue statistique. On
décompose chaque variable en une moyenne et une fluctuation :

.. math::

   f = \overline{f} + f', \qquad
   \overline{f} = \frac{1}{T}\int_{t_0}^{t_0+T} f(x, t)\,dt

où :math:`T` est grand devant les échelles de temps de la turbulence, mais petit
devant les autres temps caractéristiques (rotation d'une pale par exemple).

.. note::

   Le formalisme est statistique, mais la turbulence est déterministe : elle est
   chaotique.

L'opérateur de moyenne vérifie les axiomes de Reynolds :

- linéarité : :math:`\overline{f + g} = \overline{f} + \overline{g}` et :math:`\overline{\lambda f} = \lambda\overline{f}` ;
- préservation des constantes : :math:`\overline{\lambda} = \lambda` ;
- commutation avec les dérivées ;
- projection : :math:`\overline{f\,\overline{g}} = \overline{f}\,\overline{g}`.

On en déduit :math:`\overline{f'} = 0` et

.. math::
   :label: cl-correlation

   \overline{fg} = \overline{f}\,\overline{g} + \overline{f'g'}

Le terme :math:`\overline{f'g'}` est appelé **corrélation**, et :math:`\overline{f'^2}`
auto-corrélation. Pour un fluide incompressible,
:math:`\mathrm{div}\,\vec{\overline{v}} = 0` et :math:`\mathrm{div}\,\vec{v'} = 0`.

Équation de quantité de mouvement moyennée
------------------------------------------

On part de l'équation de Navier-Stokes incompressible selon :math:`x`, on
introduit la décomposition et on prend la moyenne. Les termes linéaires donnent
directement les mêmes termes portant sur les grandeurs moyennes. Seuls les termes
d'advection, **non linéaires**, font apparaître des termes nouveaux :

.. math::

   \overline{(\overline{u} + u')\frac{\partial (\overline{u} + u')}{\partial x}}
     = \overline{u}\frac{\partial \overline{u}}{\partial x} + \overline{u'\frac{\partial u'}{\partial x}}

et de même pour les deux autres. La somme des termes de fluctuation se réécrit

.. math::

   \overline{u'\frac{\partial u'}{\partial x}} + \overline{v'\frac{\partial u'}{\partial y}} + \overline{w'\frac{\partial u'}{\partial z}}
     = \frac{\partial \overline{u'u'}}{\partial x} + \frac{\partial \overline{u'v'}}{\partial y} + \frac{\partial \overline{u'w'}}{\partial z}
       - \overline{u'\left[ \frac{\partial u'}{\partial x} + \frac{\partial v'}{\partial y} + \frac{\partial w'}{\partial z} \right]}

où le crochet est nul puisque :math:`\mathrm{div}\,\vec{v'} = 0`. En procédant de même pour
les trois composantes :

.. admonition:: Équation RANS (incompressible)
   :class: important

   .. math::
      :label: cl-rans

      \rho\frac{\partial \vec{\overline{V}}}{\partial t} + \rho\,\overline{\overline{\mathrm{grad}}}\left(\vec{\overline{V}}\right)\cdot\vec{\overline{V}}
        = -\vec{\mathrm{grad}}\,\overline{P} + \vec{\mathrm{div}}\left( \overline{\overline{\overline{\sigma}_v}} + \overline{\overline{R}} \right)

   où :math:`\overline{\overline{R}}` est le **tenseur des contraintes de Reynolds** :

   .. math::

      \overline{\overline{R}} = -\rho\begin{bmatrix}
        \overline{u'u'} & \overline{u'v'} & \overline{u'w'} \\
        \overline{u'v'} & \overline{v'v'} & \overline{v'w'} \\
        \overline{u'w'} & \overline{v'w'} & \overline{w'w'}
      \end{bmatrix}

Problème de fermeture
---------------------

Le tenseur :math:`\overline{\overline{R}}` ne s'exprime pas en fonction de l'écoulement moyen. Comme
il est symétrique, on a ajouté **6 inconnues sans gagner d'équation** : il faut
le modéliser (voir :doc:`modeles-turbulence`).

On définit l'énergie cinétique turbulente moyenne

.. math::
   :label: cl-kt

   k_t = \frac{1}{2}\left( \overline{u'^2} + \overline{v'^2} + \overline{w'^2} \right)
   \qquad\Rightarrow\qquad
   \mathrm{tr}\left(\overline{\overline{R}}\right) = -2\rho k_t
