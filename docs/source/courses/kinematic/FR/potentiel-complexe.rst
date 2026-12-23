Potentiel complexe des vitesses
===============================

Définition
----------

Lorsqu'un écoulement est **plan, conservatif et incompressible** et qu'il est
de plus **irrotationnel**, il possède à la fois un potentiel de vitesse
:math:`\varphi` et une fonction de courant :math:`\psi`. On définit alors le
**potentiel complexe des vitesses**

.. math::
   :label: potentiel-complexe

   f(z) = \varphi(x, y) + i\, \psi(x, y)
   \qquad \text{avec} \quad z = x + iy

Lien avec la vitesse
--------------------

:math:`f` est **analytique** : la limite
:math:`\lim_{z \to z_0} \frac{f(z) - f(z_0)}{z - z_0} = \frac{\mathrm{d}f}{\mathrm{d}z}`
ne dépend pas de la direction selon laquelle :math:`z` tend vers :math:`z_0`.

- En prenant :math:`h = z - z_0` réel pur (:math:`h = x`) :

  .. math::

     \frac{\mathrm{d}f}{\mathrm{d}z} = \frac{\partial \varphi}{\partial x}
       + i \frac{\partial \psi}{\partial x} = v_x - i v_y

- En prenant :math:`h` imaginaire pur (:math:`h = iy`) :

  .. math::

     \frac{\mathrm{d}f}{\mathrm{d}z}
       = \frac{1}{i}\left( \frac{\partial \varphi}{\partial y}
       + i \frac{\partial \psi}{\partial y} \right) = v_x - i v_y

L'identification des deux expressions redonne les conditions de
Cauchy-Riemann, qui sont exactement :eq:`fonction-courant`.

.. admonition:: Vitesse complexe conjuguée
   :class: important

   .. math::
      :label: vitesse-complexe

      \frac{\mathrm{d}f}{\mathrm{d}z} = \bar{v} = (v_x - i v_y)
        = (v_r - i v_\theta)\, e^{-i\theta}

Enfin, :math:`\varphi` et :math:`\psi` étant harmoniques, :math:`f` vérifie
:math:`\Delta f = 0`.

.. admonition:: Correspondance avec zefir
   :class: tip

   :meth:`~zefir.potential.ComplexPotential.__call__` évalue :math:`f(z)` et
   :meth:`~zefir.potential.ComplexPotential.velocity` renvoie
   :math:`v_x + i v_y` (cartésien) ou :math:`v_r + i v_\theta` (cylindrique).
   Noter que ``velocity`` renvoie la vitesse, **pas** sa conjuguée
   :math:`\mathrm{d}f/\mathrm{d}z` de :eq:`vitesse-complexe`.

Écoulements élémentaires
------------------------

Écoulement plan uniforme
^^^^^^^^^^^^^^^^^^^^^^^^

.. math::

   f(z) = v_0 z
   \qquad \Rightarrow \qquad
   \varphi = v_0 x, \quad \psi = v_0 y, \quad \vec{v} = v_0 \vec{e}_x

Les lignes de courant sont les droites :math:`y = \mathrm{cste}`.

Sous incidence :math:`\alpha`, :math:`f(z) = v_0 e^{-i\alpha} z`.

.. figure:: /_static/figures/cinematique/ecoulement_uniforme.png
   :width: 60%
   :alt: Écoulement plan uniforme

   Écoulement plan uniforme.

Implémentation : :class:`zefir.potential.UniformFlow`.

Source et puits
^^^^^^^^^^^^^^^

.. math::
   :label: source

   f(z) = \frac{q_v}{2\pi} \ln(z)
        = \frac{q_v}{2\pi} \left( \ln r + i\theta \right)

d'où

.. math::

   \varphi(r, \theta) = \frac{q_v}{2\pi} \ln r,
   \qquad
   \psi(r, \theta) = \frac{q_v}{2\pi}\, \theta

et par :eq:`vitesse-complexe` :

.. math::

   \frac{\mathrm{d}f}{\mathrm{d}z} = \frac{q_v}{2\pi z}
     = \frac{q_v}{2\pi r} e^{-i\theta}
   \qquad \Rightarrow \qquad
   v_r = \frac{q_v}{2\pi r}, \quad v_\theta = 0

Les lignes de courant sont des **rayons**, les équipotentielles des **cercles
concentriques**. On parle de *source* si :math:`q_v > 0`, de *puits* si
:math:`q_v < 0`.

.. figure:: /_static/figures/cinematique/source_puits.png
   :width: 85%
   :alt: Écoulement autour d'une source ou d'un puits

   Source (:math:`q_v > 0`) et puits (:math:`q_v < 0`).

Implémentation : :class:`zefir.potential.SingularSourceFlow`.

Tourbillon singulier
^^^^^^^^^^^^^^^^^^^^

.. math::
   :label: tourbillon

   f(z) = -i\, \frac{\Gamma}{2\pi} \ln(z)

d'où :math:`v_r = 0` et :math:`v_\theta = \dfrac{\Gamma}{2\pi r}`.

Les lignes de courant sont des cercles concentriques. L'écoulement est
irrotationnel **partout sauf à l'origine**, où la vitesse diverge : c'est une
singularité. La circulation :eq:`circulation` sur tout contour entourant
l'origine vaut :math:`\Gamma`.

Implémentation : :class:`zefir.potential.SingularVortexFlow`.

Doublet linéique
^^^^^^^^^^^^^^^^

On superpose une source en :math:`z = -a` et un puits en :math:`z = +a` :

.. math::

   f(z) = \frac{q_v}{2\pi} \ln\!\left( \frac{z + a}{z - a} \right)

puis on fait tendre :math:`a \to 0` en maintenant :math:`K = 2 q_v a`
constant. En développant :

.. math::

   f(z) = \frac{q_v}{2\pi} \ln\!\left( \frac{1 + a/z}{1 - a/z} \right)
     \ \longrightarrow\ \frac{2 q_v}{2\pi} \ln\!\left( 1 + \frac{a}{z} \right)
     \ \longrightarrow\ \frac{2 q_v a}{2\pi}\, \frac{1}{z}

en utilisant :math:`\dfrac{1}{1 - a/z} \to 1 + \dfrac{a}{z}` et
:math:`\ln\!\left(1 + \dfrac{a}{z}\right) \to \dfrac{a}{z}`.

.. admonition:: Potentiel complexe du doublet
   :class: important

   .. math::
      :label: doublet

      f(z) = \frac{K}{2\pi z}
      \qquad \text{avec} \quad K = 2 q_v a

.. figure:: /_static/figures/cinematique/doublet.png
   :width: 85%
   :alt: Doublet linéique

   Passage à la limite source + puits vers le doublet linéique.

Implémentation : :class:`zefir.potential.DoubletFlow`.

.. admonition:: Vérifier le passage à la limite avec zefir
   :class: tip

   Le script ci-dessous superpose source et puits, resserre :math:`a` à
   :math:`K = 2 q_v a` constant, et compare au doublet exact::

      import numpy as np
      from zefir.potential import PotentialSuperposition, SingularSourceFlow, DoubletFlow

      K = 0.4
      z = np.array([1 + 0j, 0 + 1j, 2 - 1j])
      exact = DoubletFlow(K, (0.0, 0.0))(z)

      for a in (0.2, 0.05, 0.01):
          qv = K / (2 * a)
          pair = PotentialSuperposition()
          pair.append(SingularSourceFlow(qv, (-a, 0.0)))
          pair.append(SingularSourceFlow(-qv, (a, 0.0)))
          print(a, np.max(np.abs(pair(z) - exact)))

Superposition
-------------

L'équation de Laplace :eq:`laplace-phi` étant linéaire, toute somme de
potentiels complexes est un potentiel complexe valide :

.. math::

   f(z) = \sum_k f_k(z)

C'est le mécanisme implémenté par
:class:`zefir.potential.PotentialSuperposition`, et c'est ce qui permet de
construire l'écoulement autour d'un cylindre au chapitre suivant.

.. figure:: /_static/figures/cinematique/superposition.png
   :width: 100%
   :alt: Exemples de superposition d'écoulements

   Exemples de superposition. En rouge, la ligne de courant qui représente la
   paroi.

.. list-table:: Écoulements élémentaires — récapitulatif
   :header-rows: 1
   :widths: 24 30 46

   * - Écoulement
     - :math:`f(z)`
     - Classe zefir
   * - uniforme
     - :math:`v_0 e^{-i\alpha} z`
     - :class:`~zefir.potential.UniformFlow`
   * - source / puits
     - :math:`\dfrac{q_v}{2\pi} \ln(z - z_0)`
     - :class:`~zefir.potential.SingularSourceFlow`
   * - tourbillon
     - :math:`-i \dfrac{\Gamma}{2\pi} \ln(z - z_0)`
     - :class:`~zefir.potential.SingularVortexFlow`
   * - doublet
     - :math:`\dfrac{K}{2\pi (z - z_0)}`
     - :class:`~zefir.potential.DoubletFlow`
   * - loi puissance
     - :math:`\alpha z^\beta`
     - :class:`~zefir.potential.PowerFlow`
