Méthode des volumes finis
=========================

Méthodes de discrétisation
--------------------------

.. list-table::
   :header-rows: 1

   * - Différences finies (FDM)
     - Volumes finis (FVM)
     - Éléments finis (FEM)
   * - méthode la plus ancienne
     - la plus répandue en CFD
     - surtout en mécanique des structures, applicable aux fluides
   * - conservativité non assurée
     - conservativité garantie
     - formulation variationnelle, solution construite sur des fonctions de forme
   * - maillage structuré uniquement
     - maillage structuré ou non
     - maillage structuré ou non
   * - inconnues aux nœuds
     - inconnues : moyennes par maille
     - inconnues : coefficients des fonctions de forme

La méthode des volumes finis a été introduite par McDonald (1971) et MacCormack et
Paullay (1972). Elle découpe le domaine en petits volumes, les **mailles**, et
applique à chacun les équations sous leur forme intégrale. Il n'y a pas de contrainte
sur la forme des mailles, ce qui la rend adaptée aux géométries complexes.

Loi de conservation
-------------------

Toutes les équations du système :eq:`cfd-systeme` ont la même forme. Pour une
quantité scalaire :math:`\phi`, avec :math:`d\vec{S} = \vec{n}\,dS` :

.. math::
   :label: cfd-conservation

   \iiint \frac{\partial \phi}{\partial t}\,dV + \oiint \vec{F}\cdot d\vec{S}
     = \oiint \vec{Q}_S\cdot d\vec{S} + \iiint Q_V\,dV

où :math:`\vec{F}` est le flux convectif, :math:`\vec{Q}_S` un terme source surfacique et
:math:`Q_V` un terme source volumique.

- **Continuité** : :math:`\phi = \rho`, :math:`\vec{F} = \rho\vec{v}`, pas de source.
- **Quantité de mouvement** : :math:`\phi` devient le vecteur :math:`\rho\vec{v}`, avec
  :math:`\overline{\overline{F}} = \rho\vec{v}\otimes\vec{v}`, :math:`\overline{\overline{Q}}_S = \overline{\overline{\sigma_v}} - P\,\overline{\overline{I}}` et
  :math:`\vec{Q}_V = \rho\vec{f}_{ext}`.

Forme semi-discrète
-------------------

On stocke dans chaque maille la valeur moyenne

.. math::

   \overline{\phi}_i = \frac{1}{\Omega_i}\iiint_{\Omega_i} \phi\,dV

Si le volume :math:`\Omega_i` ne change pas au cours du temps, le premier terme de
:eq:`cfd-conservation` vaut :math:`\Omega_i\,d\overline{\phi}_i/dt`. L'intégrale de surface est
la somme des contributions des faces. Sur chacune, on définit une valeur moyenne
:math:`\vec{F}^\star` du flux (termes sources surfaciques compris).

.. admonition:: Forme semi-discrète et résidu
   :class: important

   .. math::
      :label: cfd-semi-discrete

      \frac{d\overline{\phi}_i}{dt} = -\frac{1}{\Omega_i}\sum_{faces}
        \vec{F}^\star\cdot\vec{n}\,S_{face} + \overline{Q_V}_{,i} = R_i

   :math:`R_i` est le **résidu**. Il y en a un par équation.

Ce qui sort d'une maille par une face entre dans la maille voisine : la méthode est
**conservative par construction**.

Il reste deux questions, traitées séparément :

- le **schéma spatial** : comment calculer :math:`F^\star`, donc :math:`R`, à partir
  des valeurs moyennes dans les mailles voisines ? Les mailles utilisées forment le
  **stencil** du schéma (:doc:`schema-spatial`, :doc:`riemann`) ;
- le **schéma temporel** : comment faire avancer la solution, connaissant :math:`R` ?
  (:doc:`integration-temporelle`).

En stationnaire, on cherche :math:`W` tel que :math:`R(W) = 0`. Tous les solveurs
(Fluent, elsA, OpenFOAM) font la même chose : calculer :math:`R`, puis avancer.

Conditions aux limites
----------------------

Le domaine de calcul est fini : il faut dire au solveur ce qui se passe sur chaque
frontière.

.. list-table::
   :header-rows: 1
   :widths: 32 68

   * - Frontière
     - Condition
   * - Entrée (*inlet*)
     - vitesse ou débit imposé, ou bien pression et température totales
   * - Sortie (*outlet*)
     - pression statique imposée
   * - Paroi (*wall*)
     - adhérence (vitesse nulle) en visqueux, glissement en Euler
   * - Symétrie (*symmetry*)
     - aucun flux à travers la frontière
   * - Champ lointain (*far-field*)
     - état à l'infini imposé, les ondes sortent du domaine sans se réfléchir

En subsonique, l'information remonte aussi l'écoulement : on n'impose pas tout à
l'entrée. Un choix courant est d'imposer la vitesse en entrée et la pression en
sortie.

Une condition limite est une approximation : elle doit être placée **loin de la zone
d'intérêt**. Pour un écoulement externe autour d'un corps de longueur :math:`L` (corde
ou diamètre) :

- en amont et sur les côtés : 10 à 20 :math:`L` ;
- en aval : 20 à 50 :math:`L`, pour que le sillage ait le temps de s'atténuer.

Si la sortie est trop proche d'un sillage, la pression imposée est fausse et perturbe
tout l'écoulement en amont. Pour le vérifier, on éloigne les frontières : le résultat
ne doit plus changer.
