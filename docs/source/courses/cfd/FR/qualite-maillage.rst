Qualité et convergence en maillage
==================================

Skewness
--------

La *skewness* (distorsion) quantifie la qualité d'une maille, de 0 (maille idéale) à 1
(maille dégénérée).

**Quadrilatères et hexaèdres**, à partir des angles :

.. math::

   \text{skewness} = \max\left(
     \frac{\alpha_{max} - 90°}{90°},\; \frac{90° - \alpha_{min}}{90°} \right)

.. list-table::
   :widths: 30 35 35

   * - .. figure:: /_static/figures/cfd/skew_rectangle.png
          :alt: Rectangle

          Skewness 0
     - .. figure:: /_static/figures/cfd/skew_parallelogramme.png
          :alt: Parallélogramme

          Angles minimal et maximal
     - .. figure:: /_static/figures/cfd/skew_quadrilatere.png
          :alt: Quadrilatère d'angles 45, 65, 100 et 150 degrés

          Skewness 0,67

**Triangles et tétraèdres**, par comparaison à la maille équilatérale de même cercle (ou
sphère) circonscrit :

.. math::

   \text{skewness} = \frac{\text{taille optimale} - \text{taille réelle}}
     {\text{taille optimale}}

.. figure:: /_static/figures/cfd/skew_triangle.png
   :width: 45%
   :alt: Maille réelle et maille optimale dans le même cercle circonscrit

.. list-table:: Deux maillages d'un même domaine
   :widths: 50 50

   * - .. figure:: /_static/figures/cfd/skew_maillage_tri.png
          :alt: Domaine maillé en triangles

          Triangles, pire skewness 0,517
     - .. figure:: /_static/figures/cfd/skew_maillage_quad.png
          :alt: Domaine maillé en quadrilatères

          Quadrilatères, pire skewness 0,590

Recommandations
---------------

La précision d'un schéma est établie sur un maillage uniforme : elle se dégrade sur un
maillage qui ne l'est pas.

- Faire varier la taille des mailles progressivement, dans toutes les directions.
- Minimiser les distorsions et éviter les mailles concaves.
- Garder des angles proches de l'orthogonalité.

Ces recommandations peuvent être relâchées dans les régions d'écoulement uniforme.

.. figure:: /_static/figures/cfd/recommandations.png
   :width: 60%
   :alt: Mailles déformées et variation brutale de taille

   À éviter : mailles très déformées, sauts de taille.

Convergence en maillage
-----------------------

.. admonition:: Un seul maillage ne permet pas de conclure
   :class: important

   On compare au moins **trois maillages**, raffinés d'un même facteur (par exemple 1,5
   dans chaque direction), et on trace une grandeur d'intérêt. Le calcul est convergé en
   maillage quand cette grandeur atteint un plateau.

.. figure:: /_static/figures/cfd/convergence_maillage.png
   :width: 55%
   :alt: Grandeur d'intérêt en fonction de la finesse du maillage

   Convergence en maillage d'une grandeur d'intérêt.

En 3D, raffiner d'un facteur 2 dans chaque direction multiplie le nombre de mailles par
8. La convergence en maillage ne doit pas être confondue avec la convergence du calcul,
mesurée par le résidu (:doc:`integration-temporelle`).
