Intégration temporelle et résidu
================================

Le schéma spatial fournit :math:`R(W)`. Il reste à intégrer

.. math::

   \frac{dW_i}{dt} = R_i(W), \qquad
   \frac{dW_i}{dt} \simeq \frac{W_i^{n+1} - W_i^n}{\Delta t}

à partir d'un état initial. Le choix porte sur l'instant où le résidu est évalué.

Schéma explicite
----------------

Le résidu est évalué à l'instant :math:`n`, déjà connu :

.. math::
   :label: cfd-explicite

   W_i^{n+1} = W_i^n + \Delta t\,R_i(W^n)

Chaque maille est mise à jour directement. L'itération est peu coûteuse et facile à
paralléliser, mais le calcul n'est stable que si l'information ne traverse pas plus d'une
maille par pas de temps :

.. admonition:: Condition CFL
   :class: important

   .. math::
      :label: cfd-cfl

      CFL = \frac{(|u| + c)\,\Delta t}{\Delta x} \leq 1

Le pas de temps est donc fixé par la **plus petite maille** du domaine.

.. admonition:: Ordre de grandeur
   :class: tip

   Pour une première maille de :math:`10^{-6}` m et des ondes acoustiques à
   :math:`|u| + c \simeq 340` m/s, :math:`\Delta t \simeq 3\,10^{-9}` s. Une seconde de
   temps physique demande environ :math:`3\,10^8` itérations.

Schéma implicite
----------------

Le résidu est évalué à l'instant :math:`n + 1`, encore inconnu. Toutes les mailles sont
couplées et :math:`R` n'est pas linéaire. On le linéarise, avec
:math:`\Delta W = W^{n+1} - W^n` :

.. math::

   R(W^{n+1}) \simeq R(W^n) + \frac{\partial R}{\partial W}\,\Delta W

.. admonition:: Schéma implicite linéarisé
   :class: important

   .. math::
      :label: cfd-implicite

      \left( \frac{I}{\Delta t} - \frac{\partial R}{\partial W} \right)\Delta W = R(W^n)

   :math:`\partial R/\partial W` est la matrice **jacobienne**. Elle est creuse, et le
   système linéaire est résolu par une méthode itérative (Gauss-Seidel, LU-SGS, GMRES).

.. list-table::
   :header-rows: 1

   * -
     - Explicite
     - Implicite
   * - Coût par itération
     - faible
     - élevé
   * - CFL maximal
     - environ 1
     - 10 à 1000
   * - Mémoire
     - faible
     - stockage de la jacobienne
   * - Usage
     - instationnaire rapide, LES
     - stationnaire, RANS

Les itérations sont plus chères mais beaucoup moins nombreuses : l'implicite gagne quand la
contrainte CFL est sévère.

Comparaison
-----------

.. raw:: html

   <video controls muted playsinline style="width: 100%"
          poster="../../../_static/figures/cfd/integration.png"
          src="../../../_static/figures/cfd/integration.mp4"></video>

*Advection d'un créneau avec quatre combinaisons de schémas.*

- FOU explicite, CFL 0,8 : stable.
- FOU explicite, CFL 1,1 : le calcul diverge, la condition CFL n'est pas respectée.
- Centré et Euler explicite : le calcul diverge **quel que soit le CFL**. Le schéma spatial et
  le schéma temporel se choisissent ensemble.
- FOU implicite, CFL 5 : stable avec 7 fois moins de pas, mais très diffusif. Stable ne veut
  pas dire précis.

Calcul stationnaire
-------------------

L'objectif est :math:`R(W) = 0`. Le temps n'a plus de sens physique : c'est un
**pseudo-temps** qui sert à itérer.

- **Pas de temps local** : chaque maille avance avec son propre pas,
  :math:`\Delta t_i = CFL\,\Delta x_i/(|u| + c)_i`. Les petites mailles ne ralentissent plus
  tout le domaine. Le transitoire est faux, l'état final est le même.
- **Implicite à grand CFL** : quand :math:`\Delta t \to \infty`, :eq:`cfd-implicite` devient
  :math:`-\frac{\partial R}{\partial W}\,\Delta W = R(W^n)`. C'est la méthode de Newton appliquée à
  :math:`R(W) = 0`. La convergence est très rapide, mais seulement si on part assez près de la
  solution.

En instationnaire implicite, la technique du *dual time stepping* effectue des sous-itérations
en pseudo-temps à chaque pas de temps physique.

Résidu
------

.. admonition:: Résidu
   :class: important

   .. math::

      R_i = \frac{1}{\Omega_i}\left( \sum\text{flux entrants}
        - \sum\text{flux sortants} \right) + \text{sources}

   C'est ce qui reste quand on injecte la solution courante dans les équations discrètes.
   Dans un calcul convergé, chaque maille est à l'équilibre : :math:`R_i = 0` partout.

Le solveur trace un résidu par équation, sous la forme d'une norme sur toutes les mailles
rapportée à la valeur initiale :

.. math::

   \frac{\lVert R(W^n) \rVert}{\lVert R(W^0) \rVert}

.. raw:: html

   <video controls muted playsinline style="width: 100%"
          poster="../../../_static/figures/cfd/residu.png"
          src="../../../_static/figures/cfd/residu.mp4"></video>

*Calcul stationnaire en pseudo-temps : solution et résidu au fil des itérations.*

Les trois calculs donnent la même solution finale, en environ 2500 itérations en explicite,
240 en implicite à CFL 10 et 11 à CFL 1000.

.. warning::

   Un résidu de :math:`10^{-3}`, critère par défaut de Fluent, ne prouve rien : l'arrêt est
   souvent trop tôt, ou jamais atteint. Il faut aussi surveiller les grandeurs d'intérêt
   (:math:`C_d`, :math:`C_l`, bilan de débit, sonde), qui doivent être stabilisées.

Solveurs couplés et découplés
-----------------------------

- **Approche couplée** (*density-based*), à l'origine pour le compressible : toutes les
  variables :math:`(\rho, \rho u, \rho v, \rho w, \rho E)` sont résolues en même temps.
- **Approche découplée** (*pressure-based*), à l'origine pour l'incompressible puis étendue au
  compressible.

En incompressible, l'équation de continuité :math:`\mathrm{div}\,\vec{v} = 0` devient une condition sur la
vitesse, et il n'y a plus d'équation d'évolution pour la pression. Les méthodes découplées
procèdent par **prédicteur-correcteur** :

1. prédicteur : on résout la quantité de mouvement avec le champ de pression de l'itération
   :math:`n` ;
2. la vitesse obtenue ne vérifie pas la continuité ;
3. correcteur : une équation de Poisson corrige la pression, puis la vitesse. Pour une
   solution incompressible, la pression vérifie
   :math:`\dfrac{1}{\rho}\Delta p = -\mathrm{div}\left( \overline{\overline{\mathrm{grad}}}\,\vec{v}\cdot\vec{v} \right)`.

Les algorithmes SIMPLE, SIMPLEC et PISO suivent ce principe.

Initialisation
--------------

Un calcul itératif part d'un état initial. S'il est trop loin de la solution, le calcul peut
diverger.

- **Uniforme** : les valeurs de l'entrée sont imposées dans tout le domaine (Fluent :
  *Standard Initialization, Compute from inlet*).
- **Hybride** : résolution rapide d'un écoulement potentiel (Fluent : *Hybrid
  Initialization*).
- **Reprise d'un calcul plus simple** : maillage plus grossier, schéma d'ordre 1, vitesse plus
  faible.

En stationnaire, l'état initial change en général le nombre d'itérations, pas la solution
convergée.
