Déroulement d'un calcul et sources d'erreur
===========================================

Étapes d'un calcul
------------------

Un calcul CFD enchaîne quatre étapes : la géométrie (CAO), le **maillage** du
domaine, la résolution par le **solveur**, puis le **post-traitement**.

.. list-table::
   :widths: 33 34 33

   * - .. figure:: /_static/figures/cfd/intro_geometrie.png
          :alt: Géométrie d'un profil

          Géométrie
     - .. figure:: /_static/figures/cfd/intro_maillage.png
          :alt: Maillage autour du profil

          Maillage
     - .. figure:: /_static/figures/cfd/intro_champ.png
          :alt: Champ calculé autour du profil

          Post-traitement

Sources d'erreur
----------------

.. admonition:: Trois erreurs qui se cumulent
   :class: important

   - **Erreur de modèle** : les équations résolues ne décrivent pas toute la
     physique (turbulence, loi d'état).
   - **Erreur de discrétisation** : le maillage est trop grossier ou le schéma
     numérique trop diffusif.
   - **Erreur de convergence** : le calcul itératif n'est pas terminé (résidu).

Une belle image n'est pas une preuve : il faut contrôler chacune de ces erreurs.
Le choix du modèle est traité dans :doc:`navier-stokes`, :doc:`proprietes-air` et
:doc:`turbulence`. La discrétisation l'est de :doc:`volumes-finis` à
:doc:`riemann`, et la convergence dans :doc:`integration-temporelle`.

Choix de la modélisation
------------------------

Du plus complet au plus simplifié :

.. list-table::
   :header-rows: 1
   :widths: 32 68

   * - Modèle
     - Principe
   * - DNS (*Direct Numerical Simulation*)
     - Navier-Stokes sans modèle de turbulence, toutes les échelles sont résolues
   * - LES (*Large Eddy Simulation*)
     - grandes structures résolues, petites structures modélisées
   * - DES, ZDES (*Detached Eddy Simulation*)
     - RANS près des parois, LES dans les zones décollées
   * - (U)RANS (*Reynolds Averaged Navier-Stokes*)
     - écoulement moyen, toute la turbulence est modélisée
   * - PNS, *Thin Layer*
     - Navier-Stokes simplifiées, avec une direction privilégiée
   * - Euler
     - fluide non visqueux
   * - Prandtl
     - couche limite seule (voir :doc:`/courses/boundary-layer/FR/index`)
   * - Méthodes simplifiées
     - ligne portante, profils minces, caractéristiques, choc-détente

La méthode de Boltzmann sur réseau (*Lattice-Boltzmann*) est une autre voie, qui ne
résout pas directement les équations de Navier-Stokes.
