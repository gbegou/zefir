Coefficients de pertes de charge régulières
===========================================

Analyse dimensionnelle
----------------------

:math:`f` est sans dimension et dépend de sept paramètres :

.. list-table::
   :header-rows: 1
   :widths: 15 35 50

   * - Symbole
     - Dimension
     - Désignation
   * - :math:`\rho`
     - :math:`[kg][m]^{-3}`
     - masse volumique
   * - :math:`\langle v \rangle`
     - :math:`[m][s]^{-1}`
     - vitesse débitante
   * - :math:`D`
     - :math:`[m]`
     - diamètre
   * - :math:`L`
     - :math:`[m]`
     - longueur
   * - :math:`\mu`
     - :math:`[kg][m]^{-1}[s]^{-1}`
     - viscosité dynamique
   * - :math:`\varepsilon`
     - :math:`[m]`
     - hauteur moyenne de rugosité
   * - :math:`e`
     - :math:`[m]`
     - espacement moyen de rugosité

Soit 7 paramètres et 3 dimensions.

Théorème :math:`\Pi` de Vaschy-Buckingham
-----------------------------------------

.. admonition:: Énoncé
   :class: important

   Un phénomène dépendant de :math:`p` paramètres et :math:`n` dimensions peut
   être représenté par :math:`p - n` paramètres sans dimension.

:math:`f` se détermine donc à partir de :math:`7 - 3 = 4` paramètres sans
dimension :math:`\Pi_{i \in [1,4]}`, de la forme

.. math::

   \Pi_i = \rho^{a_i} \langle v \rangle^{b_i} D^{c_i} L^{d_i} \mu^{e_i}
           \varepsilon^{f_i} e^{g_i}

On impose d'utiliser systématiquement :math:`n = 3` paramètres possédant toutes
les dimensions du problème : on choisit :math:`\rho`, :math:`\langle v \rangle`
et :math:`D`. Il reste :math:`L`, :math:`\mu`, :math:`\varepsilon` et
:math:`e`.

**Pour** :math:`\Pi_1, \Pi_3, \Pi_4`. :math:`\rho` et
:math:`\langle v \rangle` ne peuvent pas intervenir, car :math:`L`,
:math:`\varepsilon` et :math:`e` n'ont ni :math:`[kg]` (pour compenser
:math:`\rho`) ni :math:`[s]` (pour compenser :math:`\langle v \rangle`). D'où
:math:`a_{1,3,4} = b_{1,3,4} = 0` et :math:`c_{1,3,4} = -1` :

.. math::

   \Pi_1 = \frac{L}{D}, \qquad
   \Pi_3 = \frac{\varepsilon}{D}, \qquad
   \Pi_4 = \frac{e}{D}

**Pour** :math:`\Pi_2 = \rho^{a_2} \langle v \rangle^{b_2} D^{c_2} \mu`, avec
:math:`\mu \equiv [kg][m]^{-1}[s]^{-1}`, chaque dimension doit s'équilibrer :

.. math::

   [kg] &\to a_2 + 1 = 0 \\
   [s] &\to -b_2 - 1 = 0 \\
   [m] &\to -3a_2 + b_2 + c_2 - 1 = 0

soit :math:`a_2 = b_2 = c_2 = -1` et
:math:`\Pi_2 = \dfrac{\mu}{\rho \langle v \rangle D}`. En mécanique des fluides
on utilise plutôt son inverse, le **nombre de Reynolds** :eq:`reynolds`.

Expression des pertes de charge régulières
-------------------------------------------

.. math::

   \Delta H_r = f\left( \frac{L}{D}, Re, \frac{\varepsilon}{D}, \frac{e}{D} \right)
     \frac{\langle v \rangle^2}{2g}

Expérimentalement, :math:`\Delta H_r` est proportionnel à :math:`L/D`, d'où

.. admonition:: Perte de charge régulière
   :class: important

   .. math::
      :label: perte-reguliere

      \Delta H_r = \frac{L}{D}\,
        \Lambda\!\left( Re, \frac{\varepsilon}{D}, \frac{e}{D} \right)
        \frac{\langle v \rangle^2}{2g}

Effets de la rugosité de paroi
------------------------------

.. figure:: /_static/figures/pertes-de-charge/nikuradse.png
   :width: 80%
   :alt: Lois de Nikuradse

   Relation entre :math:`\log(100\Lambda)` et :math:`\log Re` pour différentes
   rugosités relatives, tracée avec les lois de Nikuradse J., 1933, *Laws of
   flow in rough pipes*, NACA. :math:`r` est le rayon du tube, :math:`k` la
   taille des grains de sable.

Régimes d'écoulement
--------------------

.. figure:: /_static/figures/pertes-de-charge/regimes_frottement.png
   :width: 90%
   :alt: Régimes d'écoulement

   Les trois régimes en échelle logarithmique.

.. list-table::
   :header-rows: 1
   :widths: 30 30 40

   * - Régime
     - Pente de :math:`\log \Lambda`
     - Droite
   * - laminaire
     - :math:`-1`
     - Hagen-Poiseuille
   * - turbulent lisse
     - :math:`-1/4`
     - Blasius
   * - turbulent rugueux
     - :math:`0`
     - horizontale

Les deux premiers régimes sont dits *hydrauliquement lisses*, le dernier
*hydrauliquement rugueux*.

Diagramme de Moody
------------------

Le diagramme de Moody regroupe tous les régimes sur un même graphe
:math:`\Lambda = \Lambda(Re, \varepsilon/D)`.

.. figure:: /_static/figures/pertes-de-charge/moody.png
   :width: 100%
   :alt: Diagramme de Moody

   Diagramme de Moody, tracé avec la formule de Colebrook-White. La courbe en
   tirets marque le début du régime rugueux.

.. list-table:: Rugosité de quelques matériaux
   :header-rows: 1
   :widths: 65 35

   * - Matériau
     - :math:`\varepsilon` (mm)
   * - Béton grossier
     - 0,25
   * - Béton neuf lisse
     - 0,025
   * - Tube laminé
     - 0,0025
   * - Verre, Plexiglas
     - 0,0025
   * - Fer, fonte
     - 0,15
   * - Égout usé
     - 3,0
   * - Acier, revêtement ciment
     - 0,1
   * - Acier rouillé
     - 0,5
   * - Acier de construction ou forgé
     - 0,025
   * - Canalisation d'eau usée
     - 1,0

Calcul de :math:`\Lambda`
-------------------------

**Régime laminaire — Hagen-Poiseuille**

.. math::
   :label: hagen-poiseuille

   \Lambda = \frac{64}{Re}

**Régime turbulent lisse**

- si :math:`Re < 10^5` — **Blasius** :

  .. math::

     \Lambda = \frac{0{,}316}{Re^{1/4}}

- si :math:`Re > 10^5` — **Kármán-Prandtl** :

  .. math::

     \frac{1}{\sqrt{\Lambda}} = 2\log\left( Re \sqrt{\Lambda} \right) - 0{,}8
       \simeq 2\log\left( \frac{Re\sqrt{\Lambda}}{2{,}51} \right)

**Régime turbulent rugueux**

- si :math:`Re < 4000` — **Kármán-Prandtl** :

  .. math::

     \frac{1}{\sqrt{\Lambda}} = 2\log\left( \frac{D}{\varepsilon} \right) + 1{,}14

- si :math:`Re > 4000` — **Colebrook-White** :

  .. math::
     :label: colebrook

     \frac{1}{\sqrt{\Lambda}} = -2\log\left(
       \frac{\varepsilon/D}{3{,}71} + \frac{2{,}51}{Re\sqrt{\Lambda}} \right)

.. important::

   Colebrook-White est **implicite** en :math:`\Lambda`. Son approximation
   explicite est la formule de **Haaland** :

   .. math::
      :label: haaland

      \frac{1}{\sqrt{\Lambda}} = -1{,}8 \log\left(
        \left( \frac{\varepsilon/D}{3{,}7} \right)^{1{,}1} + \frac{6{,}9}{Re} \right)

   La résolution numérique de la forme implicite est traitée au chapitre
   :doc:`resolution-numerique`.

Bilan
-----

.. math::

   \Delta H_r = \sum_k \left( \Lambda_k \frac{L_k}{D_k}
     \frac{\langle v \rangle_k^2}{2g} \right)
   \qquad\qquad
   \Delta H_s = \sum_k \left( \zeta_k \frac{\langle v \rangle_k^2}{2g} \right)

puis :math:`\Delta H = \Delta H_r + \Delta H_s` et
:math:`\mathcal{P}_\mu = \rho g q_v \Delta H`.
