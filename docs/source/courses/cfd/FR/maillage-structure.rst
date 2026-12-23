Maillage structuré
==================

Le maillage joue un rôle essentiel dans la précision d'un calcul, et sa génération
peut prendre beaucoup de temps sur une géométrie complexe. Il existe trois grands
types de maillage : structuré, non structuré et cartésien
(:doc:`maillage-non-structure`).

Principe
--------

Un maillage structuré est formé de familles de lignes qui se croisent, une par
dimension d'espace : chaque nœud est à l'intersection d'une ligne de chaque famille.
Le maillage est déformé pour épouser la géométrie (approche *body-fitted*).

Les coordonnées des nœuds sont stockées dans des tableaux réguliers :

.. math::

   X = \begin{pmatrix}
     x_{1{,}1} & x_{2{,}1} & \cdots & x_{N_i,1} \\
     \vdots & \vdots & & \vdots \\
     x_{1,N_j} & x_{2,N_j} & \cdots & x_{N_i,N_j}
   \end{pmatrix}, \qquad
   Y = \begin{pmatrix}
     y_{1{,}1} & y_{2{,}1} & \cdots & y_{N_i,1} \\
     \vdots & \vdots & & \vdots \\
     y_{1,N_j} & y_{2,N_j} & \cdots & y_{N_i,N_j}
   \end{pmatrix}

- Les nœuds voisins se lisent directement dans les tableaux : le calcul est économe en
  temps et en mémoire.
- La précision est meilleure qu'avec les autres types, à condition que le maillage soit
  **régulier** : des mailles très déformées dégradent le résultat quel que soit le
  schéma.
- Ajouter un point localement impose d'ajouter une ligne de chaque famille, ce qui
  modifie tout le domaine.

Topologies
----------

Selon la géométrie, certaines topologies sont plus adaptées que d'autres.

.. list-table::
   :widths: 33 34 33

   * - .. figure:: /_static/figures/cfd/grille_H.png
          :alt: Grille en H

          Grille en H
     - .. figure:: /_static/figures/cfd/grille_C.png
          :alt: Grille en C

          Grille en C
     - .. figure:: /_static/figures/cfd/grille_O.png
          :alt: Grille en O

          Grille en O

Les mailles sont plus fines au bord d'attaque et près de la paroi, où l'écoulement
varie le plus.

Maillage multi-bloc
-------------------

Pour gagner en flexibilité, on combine des topologies élémentaires dans différentes
régions du domaine : c'est l'approche **multi-bloc**. Construire la topologie d'une
géométrie complexe peut demander plusieurs mois de travail.

.. figure:: /_static/figures/cfd/multibloc_H.png
   :width: 80%
   :alt: Maillage en H à 6 blocs autour d'un profil

   Topologie en H à 6 blocs.

.. figure:: /_static/figures/cfd/topologie_CH.png
   :width: 60%
   :alt: Topologie C-H autour d'un profil

   Topologie C-H : elle permet de concentrer les lignes de maillage dans le sillage.

Pour une conduite circulaire, un seul bloc en H donne des mailles très déformées, donc
une perte de précision. La topologie O-H (*butterfly*) à 5 blocs l'évite.

.. list-table::
   :widths: 50 50

   * - .. figure:: /_static/figures/cfd/conduite_H.png
          :alt: Section circulaire maillée avec un bloc en H

          Un bloc en H
     - .. figure:: /_static/figures/cfd/conduite_OH.png
          :alt: Section circulaire maillée avec une topologie O-H

          Topologie O-H à 5 blocs

Raccords non coïncidents
------------------------

Autoriser des raccords non coïncidents entre blocs apporte de la flexibilité. Les nœuds
non connectés sont appelés *hanging nodes*. Le solveur doit assurer, par interpolation,
un transfert d'information assez précis à travers le raccord.

.. list-table::
   :widths: 50 50

   * - .. figure:: /_static/figures/cfd/raccord_coincident.png
          :alt: Raccord coïncident

          Raccord coïncident
     - .. figure:: /_static/figures/cfd/raccord_non_coincident.png
          :alt: Raccord non coïncident

          Raccord non coïncident

Méthode chimère
---------------

L'écoulement est calculé sur des maillages indépendants qui se recouvrent (*overset*).
L'information passe d'un maillage à l'autre par interpolation, ce qui est délicat.
Cette technique est très utilisée pour des corps en mouvement relatif, avec un maillage
attaché à chaque corps.

.. figure:: /_static/figures/cfd/chimere.png
   :width: 60%
   :alt: Maillage chimère autour d'un profil

   Maillage de corps recouvrant une grille de fond.

Raffinement de couche limite
----------------------------

Dans une couche limite, l'écoulement varie surtout dans la direction normale à la
paroi. Les mailles y sont donc très allongées (forte **anisotropie**). Leur hauteur
augmente selon une progression géométrique :

.. math::
   :label: cfd-expansion

   \Delta y_j = \Delta y_1\,r^{\,j-1}

où :math:`r` est la raison (*expansion ratio*), environ 1,2 en RANS. Le nombre de
couches nécessaires pour couvrir la hauteur :math:`\delta` est

.. math::

   N = \log_r\left( 1 - \frac{(1 - r)\,\delta}{\Delta y_1} \right)

.. figure:: /_static/figures/cfd/raffinement_cl.png
   :width: 65%
   :alt: Progression géométrique des mailles dans la couche limite

   Mailles resserrées à la paroi.

.. admonition:: Exemple
   :class: tip

   Pour :math:`\delta = 20` mm, :math:`\Delta y_1 = 10` µm et :math:`r = 1{,}2`,
   il faut :math:`N \simeq 33` couches.
