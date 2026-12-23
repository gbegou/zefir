.. _couche-limite:

Chapitre 4 — Couche limite
==========================

Ce cours établit les équations de la couche limite, laminaire puis turbulente,
et les relations qui en découlent. Les démonstrations ne sont pas à connaître
par cœur. Il s'agit de :

- connaître les phénomènes physiques ;
- connaître l'existence des relations, leurs hypothèses et leurs limites ;
- savoir estimer un effort de frottement ou un flux de chaleur en fonction des
  nombres de Mach et de Reynolds ;
- savoir interpréter un calcul CFD, un essai ou une visualisation.

.. toctree::
   :maxdepth: 2
   :caption: Cours

   definitions
   equations-prandtl
   turbulente
   grandeurs-integrales
   plaque-plane
   gradient-pression
   compressibilite
   transition
   exercices

.. toctree::
   :maxdepth: 2
   :caption: Annexes

   resolution-numerique
   equations-rans
   modeles-turbulence

Notations
---------

.. list-table::
   :header-rows: 1
   :widths: 25 75

   * - Symbole
     - Définition
   * - :math:`u, v`
     - vitesses longitudinale (selon :math:`x`) et normale à la paroi (selon :math:`y`)
   * - indice :math:`e`
     - valeur à la frontière de la couche limite
   * - indice :math:`p`
     - valeur à la paroi
   * - :math:`\delta, \delta_T`
     - hauteurs de couche limite dynamique et thermique
   * - :math:`\delta_1, \theta`
     - épaisseurs de déplacement et de quantité de mouvement
   * - :math:`\tau_p, C_f`
     - contrainte de frottement à la paroi, coefficient de frottement
   * - :math:`\Phi_p, C_h`
     - flux de chaleur à la paroi **reçu par le fluide**, coefficient de flux de chaleur
   * - :math:`h_i`
     - enthalpie totale (d'arrêt)
   * - :math:`u_\tau, u^+, y^+`
     - vitesse de frottement, vitesse et distance à la paroi réduites

Références
----------

- J. Cousteix, *Couche limite laminaire*, Cépaduès.
- J. Cousteix, *Turbulence et couche limite*, Cépaduès.
- G. Bégou, *Prévision de la transition laminaire-turbulent dans le code elsA par
  la méthode des paraboles*, thèse, `theses.fr <https://theses.fr>`_.
- M. Drela, *Flight Vehicle Aerodynamics*, MIT Press, 2014.
- M. Van Dyke, *An Album of Fluid Motion*, pour les visualisations.
- `Fundamentals of Boundary Layers
  <https://www.youtube.com/watch?v=wMxK2GtFFq0&t=158s>`_, vidéo.
