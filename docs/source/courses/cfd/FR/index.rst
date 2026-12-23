.. _cfd:

Chapitre 5 — Introduction à la CFD
==================================

La CFD (*Computational Fluid Dynamics*) résout numériquement les équations de la
mécanique des fluides. Ce cours d'introduction suit les étapes d'un calcul : choix
du modèle physique, maillage, schéma spatial, puis intégration temporelle.

.. toctree::
   :maxdepth: 2

   deroulement
   navier-stokes
   proprietes-air
   turbulence
   volumes-finis
   maillage-structure
   maillage-non-structure
   qualite-maillage
   schema-spatial
   riemann
   integration-temporelle
   validation
   glossaire

Notations
---------

.. list-table::
   :header-rows: 1
   :widths: 25 75

   * - Symbole
     - Définition
   * - :math:`\Omega_i`
     - volume de la maille :math:`i`
   * - :math:`\overline{\phi}_i`
     - valeur moyenne de :math:`\phi` dans la maille :math:`i`
   * - :math:`W`
     - vecteur d'état :math:`(\rho, \rho v_x, \rho v_y, \rho v_z, \rho E)`
   * - :math:`F^\star`
     - flux numérique à une face
   * - :math:`R_i`
     - résidu dans la maille :math:`i`
   * - :math:`h_i`
     - enthalpie totale (dans les équations de l'énergie)
   * - :math:`c`
     - vitesse du son

Références
----------

- H. K. Versteeg, W. Malalasekera, *An Introduction to Computational Fluid
  Dynamics: The Finite Volume Method*, Pearson, 2007.
- J. Blazek, *Computational Fluid Dynamics: Principles and Applications*,
  Elsevier, 2015.
- C. Hirsch, *Numerical Computation of Internal and External Flows*, Elsevier, 2007.
- E. F. Toro, *Riemann Solvers and Numerical Methods for Fluid Dynamics*, Springer,
  2009.
