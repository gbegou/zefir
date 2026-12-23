Maillages non structuré et cartésien
====================================

Maillage non structuré
----------------------

Le domaine est rempli avec des éléments de forme arbitraire, reliés entre eux aux
nœuds :

- en 2D : triangles, quadrilatères ou polygones ;
- en 3D : tétraèdres, hexaèdres, prismes, pyramides ou polyèdres.

.. figure:: /_static/figures/cfd/non_structure.png
   :width: 55%
   :alt: Maillage triangulaire autour d'un profil

   Maillage non structuré autour d'un profil.

L'information est stockée dans deux tables : la table des nœuds (coordonnées, sans
ordre particulier) et la table des éléments (nœuds associés à chaque élément). Accéder
aux éléments voisins demande de construire et d'interroger une table de
**connectivité**, d'où plus de mémoire et de temps de calcul qu'en structuré.

En contrepartie, on gagne une plus grande flexibilité sur les géométries complexes et
l'accès aux techniques de maillage automatique.

Triangulation de Delaunay
~~~~~~~~~~~~~~~~~~~~~~~~~

Triangles et tétraèdres peuvent être générés automatiquement à partir d'un nuage de
nœuds. Dans une triangulation de Delaunay, aucun nœud n'est à l'intérieur du cercle
circonscrit à un triangle. Les mailles ne se recouvrent pas, et l'angle minimum des
triangles est maximisé.

.. list-table::
   :widths: 50 50

   * - .. figure:: /_static/figures/cfd/delaunay_non.png
          :alt: Un nœud est à l'intérieur du cercle circonscrit

          Critère non respecté
     - .. figure:: /_static/figures/cfd/delaunay_oui.png
          :alt: Aucun nœud à l'intérieur du cercle circonscrit

          Critère respecté

La triangulation est rapide, même en 3D. Sur une géométrie complexe, le temps passe
surtout dans la préparation de la CAO, les couches limites et le contrôle de la
qualité.

Polyèdres
~~~~~~~~~

Les mailles polyédriques sont générées par agglomération : on relie les barycentres des
triangles qui partagent un même nœud, et on ajoute des nœuds sur la frontière du
domaine.

.. list-table::
   :widths: 33 34 33

   * - .. figure:: /_static/figures/cfd/poly_1.png
          :alt: Maillage triangulaire initial

          Triangles
     - .. figure:: /_static/figures/cfd/poly_2.png
          :alt: Barycentres reliés autour des nœuds intérieurs

          Barycentres reliés
     - .. figure:: /_static/figures/cfd/poly_3.png
          :alt: Maillage polygonal final

          Maillage polygonal

Raffinement automatique
~~~~~~~~~~~~~~~~~~~~~~~

Le non structuré permet le raffinement automatique de maillage (AMR, *Adaptive Mesh
Refinement*) selon un critère : gradient de masse volumique ou de pression, sensibilité
de la solution. On enchaîne alors maillage initial, calcul et adaptation du maillage,
jusqu'à obtenir la précision voulue.

À grand nombre de Mach, une initialisation uniforme peut faire diverger le calcul. On
peut initialiser à un Mach plus faible, ou augmenter progressivement le Mach au cours
des premières adaptations.

Couche limite
~~~~~~~~~~~~~

Un maillage purement tétraédrique ou polyédrique n'est pas adapté à la couche limite :

- des tétraèdres très déformés près de la paroi font perdre de la précision ;
- des tétraèdres isotropes respectant :math:`\Delta y^+ \simeq 1` demanderaient un très
  grand nombre de mailles.

La solution est un maillage **hybride** : des couches de prismes dans la couche limite,
des tétraèdres dans le reste du domaine.

.. list-table::
   :widths: 42 58

   * - .. figure:: /_static/figures/cfd/tetra_paroi.png
          :alt: Couche limite maillée en triangles

          Triangles déformés à la paroi
     - .. figure:: /_static/figures/cfd/hybride.png
          :alt: Maillage hybride autour d'un profil

          Maillage hybride

Maillage cartésien
------------------

Les nœuds sont équidistants et les mailles sont des carrés (2D) ou des cubes (3D). Le
raffinement local divise les mailles en sous-mailles : on parle de *quadtree* en 2D et
d'*octree* en 3D. Le procédé peut être automatisé.

.. figure:: /_static/figures/cfd/cartesien_raffinements.png
   :width: 65%
   :alt: Quatre niveaux de raffinement cartésien

   Raffinements successifs d'un maillage cartésien.

Les parois courbes demandent un traitement spécial :

- **marches d'escalier** (*staircase*) : les mailles hors du domaine sont supprimées ;
- **frontières immergées** (IBM) : les mailles sont conservées de part et d'autre de la
  paroi, et un traitement spécifique impose la condition de paroi ;
- **cut-cells** : l'intersection de la paroi avec les mailles crée des mailles de
  frontière de forme arbitraire.

.. list-table::
   :widths: 50 50

   * - .. figure:: /_static/figures/cfd/frontiere_immergee.png
          :alt: Frontière en marches d'escalier ou immergée

          Marches d'escalier ou IBM (points)
     - .. figure:: /_static/figures/cfd/cut_cell.png
          :alt: Mailles coupées par la paroi

          Cut-cells
