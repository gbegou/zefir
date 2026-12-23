Écoulement autour d'un cylindre
===============================

Potentiel complexe
------------------

L'écoulement d'un fluide parfait autour d'un cylindre de rayon :math:`R` placé
dans un courant uniforme :math:`\vec{v} = v_0 \vec{e}_x` s'obtient par
superposition de trois écoulements élémentaires :

.. math::
   :label: cylindre

   f(z) = \underbrace{v_0 z}_{\text{uniforme}}
        + \underbrace{v_0 \frac{R^2}{z}}_{\text{doublet en } O}
        + \underbrace{\left(-i \frac{\Gamma}{2\pi} \ln z\right)}_{\text{tourbillon en } O}

La comparaison avec :eq:`doublet` donne l'intensité du doublet :
:math:`K = 2\pi v_0 R^2`.

Deux cas sont à distinguer : **sans circulation** (:math:`\Gamma = 0`) et
**avec circulation** (:math:`\Gamma \neq 0`).

Cas sans circulation
--------------------

Avec :math:`\Gamma = 0` et :math:`z = re^{i\theta}` :

.. math::

   \psi(r, \theta) = v_0 \left( r - \frac{R^2}{r} \right) \sin\theta

La ligne :math:`\psi = 0` contient le cercle :math:`r = R` : le cylindre est
bien une ligne de courant, ce qui vérifie la condition de glissement du fluide
parfait.

Les composantes de vitesse sont

.. math::

   v_r = v_0 \left( 1 - \frac{R^2}{r^2} \right) \cos\theta,
   \qquad
   v_\theta = -v_0 \left( 1 + \frac{R^2}{r^2} \right) \sin\theta

Sur la paroi (:math:`r = R`) : :math:`v_r = 0` et
:math:`v_\theta = -2 v_0 \sin\theta`. La vitesse est donc **doublée** aux
points :math:`\theta = \pm \pi/2`, et nulle aux **points d'arrêt**
:math:`\theta = 0` et :math:`\theta = \pi`.

.. figure:: /_static/figures/cinematique/cylindre.png
   :width: 75%
   :alt: Cylindre sans circulation

   Écoulement autour d'un cylindre sans circulation.

.. admonition:: Tracé avec zefir
   :class: tip

   ::

      import numpy as np
      import matplotlib.pyplot as plt
      from zefir.potential import PotentialSuperposition, UniformFlow, DoubletFlow

      v0, R = 1.0, 0.5
      flow = PotentialSuperposition()
      flow.append(UniformFlow((v0, 0.0)))
      flow.append(DoubletFlow(2 * np.pi * v0 * R**2, (0.0, 0.0)))

      x, y = np.meshgrid(np.linspace(-2, 2, 400), np.linspace(-1.5, 1.5, 400))
      z = x + 1j * y
      psi = flow(z).imag
      psi[np.abs(z) < R] = np.nan

      plt.contour(x, y, psi, levels=40)
      plt.gca().set_aspect("equal")

Cas avec circulation
--------------------

Avec :math:`\Gamma \neq 0`, la fonction de courant devient

.. math::

   \psi(r, \theta) = v_0 \left( r - \frac{R^2}{r} \right) \sin\theta
                   - \frac{\Gamma}{2\pi} \ln \frac{r}{R}

et la vitesse pariétale

.. math::

   v_\theta(R, \theta) = -2 v_0 \sin\theta + \frac{\Gamma}{2\pi R}

Points d'arrêt
^^^^^^^^^^^^^^

Ils sont donnés par :math:`v_\theta(R, \theta) = 0`, soit

.. math::
   :label: points-arret

   \sin \theta_a = \frac{\Gamma}{4 \pi R v_0}

Trois régimes apparaissent selon la valeur de
:math:`\left| \Gamma \right| / (4\pi R v_0)` :

- :math:`< 1` : deux points d'arrêt distincts sur le cylindre ;
- :math:`= 1` : les deux points d'arrêt se confondent ;
- :math:`> 1` : plus de point d'arrêt sur le cylindre, il se détache dans
  l'écoulement.

.. figure:: /_static/figures/cinematique/cylindre_circulation.png
   :width: 75%
   :alt: Cylindre avec circulation

   Écoulement avec circulation (:math:`\Gamma > 0`) : les points d'arrêt se
   déplacent vers le haut du cylindre.

.. figure:: /_static/figures/cinematique/cylindre_points_arret.png
   :width: 100%
   :alt: Points d'arrêt

   Position des points d'arrêt selon l'intensité de la circulation. Le cas
   :math:`\Gamma > 4\pi v_0 R`, avec du fluide captif autour du cylindre, n'est
   pas physique : c'est une limite de la modélisation.

.. admonition:: Effet Magnus
   :class: note

   La mise en rotation du cylindre entraîne le fluide par viscosité et crée en
   pratique cette circulation. La dissymétrie haut/bas qui en résulte produit
   une force perpendiculaire à l'écoulement : c'est l'**effet Magnus**, celui
   qui fait dévier une balle liftée.

Efforts de pression et paradoxe de d'Alembert
---------------------------------------------

En intégrant la pression pariétale donnée par Bernoulli,

.. math::

   P(R, \theta) = P_0 + \frac{1}{2}\rho\left(v_0^2 - v_\theta^2(R, \theta)\right)

sur le contour du cylindre, on obtient

.. math::
   :label: kutta-joukowski

   F_x = 0
   \qquad\qquad
   F_y = -\rho v_0 \Gamma

.. admonition:: Paradoxe de d'Alembert
   :class: important

   La **traînée est nulle** (:math:`F_x = 0`), quelle que soit la circulation.
   Ce résultat contredit frontalement l'expérience : un cylindre dans un
   écoulement réel subit bien une traînée.

   La résolution tient à l'hypothèse de fluide parfait. En fluide réel, la
   viscosité impose une condition d'adhérence à la paroi, d'où une **couche
   limite** qui décolle et forme un sillage. La théorie potentielle, faute de
   viscosité, ne peut pas représenter ce mécanisme.

La composante :math:`F_y = -\rho v_0 \Gamma` est le **théorème de
Kutta-Joukowski** : la portance est proportionnelle à la circulation. C'est le
résultat fondateur de l'aérodynamique des profils.

.. figure:: /_static/figures/cinematique/cylindre_pression.png
   :width: 90%
   :alt: Répartition de pression sur le cylindre sans circulation

   Pression sur la paroi sans circulation, avec
   :math:`C_p = (P - P_0) / \frac{1}{2}\rho v_0^2`. Elle est symétrique entre
   l'amont et l'aval : la traînée est nulle.

Références
----------

.. todo::

   Reprendre la bibliographie de la planche 54 du support PowerPoint.
