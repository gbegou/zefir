Potentiel des vitesses et fonction de courant
=============================================

Potentiel des vitesses
----------------------

Soit un écoulement **irrotationnel**, c'est-à-dire dont les particules fluides
ne subissent pas de rotation pure. Il vérifie

.. math::

   \vec{\mathrm{rot}}\,\vec{v} = \vec{0}
   \quad \Longleftrightarrow \quad
   \exists\, \varphi \ \big/ \ \vec{v} = \vec{\mathrm{grad}}\, \varphi

où :math:`\varphi` est le **potentiel des vitesses**. L'équivalence repose sur
l'identité d'analyse vectorielle
:math:`\vec{\mathrm{rot}}(\vec{\mathrm{grad}}\, f) = \vec{0}`.

Un tel écoulement est qualifié d'**écoulement potentiel**.

**Cas du fluide parfait, incompressible et conservatif.** En combinant
:math:`\mathrm{div}\,\vec{v} = 0` et :math:`\vec{v} = \vec{\mathrm{grad}}\,\varphi`,
le potentiel vérifie l'**équation de Laplace** :

.. math::
   :label: laplace-phi

   \Delta \varphi = \frac{\partial^2 \varphi}{\partial x^2}
                  + \frac{\partial^2 \varphi}{\partial y^2}
                  + \frac{\partial^2 \varphi}{\partial z^2} = 0

C'est ce caractère **linéaire** qui autorise la superposition d'écoulements
élémentaires, exploitée au chapitre :doc:`potentiel-complexe`.

Fonction de courant
-------------------

Soit maintenant un écoulement incompressible et conservatif dans le plan
:math:`xy`.

De :math:`\mathrm{div}\,\vec{v} = 0` et de l'identité
:math:`\mathrm{div}(\vec{\mathrm{rot}}\,\vec{F}) = 0`, il existe un
**potentiel vecteur** :math:`\vec{A}` tel que
:math:`\vec{v} = \vec{\mathrm{rot}}\,\vec{A}`.

Avec les hypothèses bidimensionnelles :math:`v_z = 0` et
:math:`\partial / \partial z = 0`, seule la composante :math:`A_z` subsiste. En
posant :math:`\psi(x, y) = A_z`, on obtient la **fonction de courant** :

.. math::
   :label: fonction-courant

   v_x = \frac{\partial \psi}{\partial y}
   \qquad\qquad
   v_y = -\frac{\partial \psi}{\partial x}

Propriétés
----------

.. list-table::
   :header-rows: 1
   :widths: 25 37 38

   * -
     - Potentiel :math:`\varphi`
     - Fonction de courant :math:`\psi`
   * - existe si
     - écoulement irrotationnel
     - écoulement plan et conservatif
   * - définition
     - :math:`\vec{v} = \vec{\mathrm{grad}}\,\varphi`
     - :math:`v_x = \partial_y \psi,\ v_y = -\partial_x \psi`
   * - en cylindrique
     - :math:`v_r = \partial_r \varphi,\ v_\theta = \tfrac{1}{r}\partial_\theta \varphi`
     - :math:`v_r = \tfrac{1}{r}\partial_\theta \psi,\ v_\theta = -\partial_r \psi`
   * - équation vérifiée
     - :math:`\Delta \varphi = 0` (si conservatif)
     - :math:`\Delta \psi = 0` (si irrotationnel)

Lien entre fonction de courant et lignes de courant
---------------------------------------------------

Le long d'une ligne de courant, :eq:`ligne-de-courant` impose
:math:`v_x\,\mathrm{d}y - v_y\,\mathrm{d}x = 0`. En y substituant
:eq:`fonction-courant` :

.. math::

   \mathrm{d}\psi = \frac{\partial \psi}{\partial x}\mathrm{d}x
                  + \frac{\partial \psi}{\partial y}\mathrm{d}y
                  = -v_y\,\mathrm{d}x + v_x\,\mathrm{d}y = 0

.. admonition:: Résultat central
   :class: important

   Les **lignes de courant sont les isovaleurs de** :math:`\psi`. Tracer
   :math:`\psi = \mathrm{cste}` revient à tracer l'écoulement.

De plus, la différence :math:`\psi_2 - \psi_1` entre deux lignes de courant est
égale au débit volumique s'écoulant entre elles.

Orthogonalité des réseaux
-------------------------

En 2D, :math:`\vec{\mathrm{grad}}\,\varphi \cdot \vec{\mathrm{grad}}\,\psi
= v_x(-v_y) + v_y v_x = 0`.

Les équipotentielles :math:`\varphi = \mathrm{cste}` et les lignes de courant
:math:`\psi = \mathrm{cste}` forment donc deux réseaux **orthogonaux** en tout
point où la vitesse ne s'annule pas.

.. admonition:: Mise en œuvre dans zefir
   :class: tip

   Tout objet de :mod:`zefir.potential` renvoie le potentiel complexe
   :math:`f = \varphi + i\psi`. Les lignes de courant s'obtiennent donc en
   traçant les isovaleurs de la partie imaginaire, et les équipotentielles
   celles de la partie réelle::

      import numpy as np
      import matplotlib.pyplot as plt
      from zefir.potential import UniformFlow

      flow = UniformFlow((1.0, 0.0))
      x, y = np.meshgrid(np.linspace(-1, 1, 200), np.linspace(-1, 1, 200))
      f = flow(x + 1j * y)

      plt.contour(x, y, f.imag, levels=30)   # lignes de courant
      plt.contour(x, y, f.real, levels=30)   # équipotentielles
      plt.gca().set_aspect("equal")

.. admonition:: Applications — partiel 2019
   :class: tip

   .. todo::

      Reprendre les applications des planches 26, 28 et 30 du support
      PowerPoint.
