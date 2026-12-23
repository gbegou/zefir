Transition laminaire-turbulent
==============================

Mécanismes
----------

Une couche limite laminaire devient turbulente quand des perturbations de
l'écoulement s'y amplifient. Plusieurs scénarios existent selon l'écoulement :

- ondes de **Tollmien-Schlichting**, en écoulement 2D à basse vitesse ;
- instabilités **crossflow**, sur les parois en flèche ;
- **modes de Mack**, à grande vitesse.

Effets en hypersonique
----------------------

La nature de la couche limite change les grandeurs qui intéressent l'ingénieur :

.. list-table::
   :header-rows: 1

   * - État de la couche limite
     - Flux de chaleur
     - Décollement
   * - Laminaire
     - faible
     - important
   * - Transitionnelle
     - maximum
     - variable, instationnaire
   * - Turbulente
     - fort
     - minimal ou inexistant

.. figure:: /_static/figures/couche-limite/flux_transition.png
   :width: 60%
   :alt: Évolution du flux de chaleur à la paroi pendant la transition

   Évolution du flux de chaleur à la paroi le long d'une couche limite qui
   transitionne.

Les trois états peuvent être rencontrés sur une même trajectoire. La transition
entraîne :

- un **surflux** de chaleur, donc un risque pour les protections thermiques ;
- une modification du **décollement**, donc des coefficients aérodynamiques, de
  la stabilité, de l'efficacité des gouvernes et de la manœuvrabilité.

L'incertitude sur la position de la transition impose des marges sur les
protections thermiques, la stabilité et les gouvernes.

Les essais au sol prévoient mal cette position : le bruit d'une soufflerie n'est
pas représentatif du vol, et respecter les nombres de Mach et de Reynolds ne
suffit pas. Les calculs ont la même limite, car ils ont besoin des perturbations
extérieures comme donnée d'entrée.

Déclenchement par rugosités
---------------------------

Une couche limite laminaire décolle facilement. Sur les rampes d'une entrée d'air
de statoréacteur, l'interaction entre une onde de choc et une couche limite
laminaire favorise l'entrée en pompage. On peut donc chercher à **déclencher** la
transition avec des rugosités isolées ou réparties.

Leur hauteur :math:`k` est dimensionnée par un nombre de Reynolds de rugosité :

.. math::
   :label: cl-rekk

   Re_{kk} = \frac{k\,u(k)}{\nu}

Deux difficultés se présentent : choisir la valeur critique de :math:`Re_{kk}`, et
connaître le profil :math:`u(y)`.

.. admonition:: Exemple : dimensionnement d'une rugosité (partiel 2021-2022)
   :class: tip

   On cherche :math:`k` tel que :math:`Re_{kk} = 400`, avec
   :math:`\delta = 2{,}25` mm, :math:`u_e = 40` m/s et
   :math:`\nu = 1{,}5\,10^{-5}` m²/s. Le profil laminaire est approché par
   :math:`\dfrac{u}{u_e} = 2\dfrac{y}{\delta} - \left(\dfrac{y}{\delta}\right)^2`.

   1. Montrer que :math:`k` est solution de

      .. math::

         a_0 = Re_{kk}\,\frac{\nu}{u_e\delta}
           = 2\left(\frac{k}{\delta}\right)^2 - \left(\frac{k}{\delta}\right)^3

      et donner la valeur de :math:`a_0`.
   2. Les racines du polynôme :math:`-x^3 + 2x^2 - a_0` sont :math:`-0{,}175`,
      :math:`0{,}19` et :math:`1{,}98`. Laquelle faut-il choisir ? En déduire
      :math:`k`.

.. admonition:: Corrigé
   :collapsible: closed

   1. En :math:`y = k`,

      .. math::

         Re_{kk} = \frac{u_e k}{\nu}
           \left[ 2\frac{k}{\delta} - \left(\frac{k}{\delta}\right)^2 \right]

      On multiplie par :math:`\nu/(u_e\delta)` pour obtenir l'équation demandée,
      avec :math:`a_0 = 0{,}067`.
   2. Le profil n'est valable que dans la couche limite, donc
      :math:`0 < k/\delta < 1` : :math:`k/\delta = 0{,}19` et :math:`k = 0{,}43` mm.
