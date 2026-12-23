Exercices
=========

Les énoncés viennent de partiels. Les corrigés sont repliés.

Veine de soufflerie (partiel 2023)
----------------------------------

Un écoulement bidimensionnel, incompressible et turbulent se développe entre deux
plaques de longueur :math:`L = 5` m, distantes de :math:`h_0 = 0{,}7` m à l'entrée.
L'écoulement amont est uniforme (:math:`U_0`, :math:`\rho`) et
:math:`\nu = 1{,}5\,10^{-5}` m²/s. On donne

.. math::

   \delta_1(x) = 0{,}0475\,\frac{x}{Re_x^{1/5}}

et on prend :math:`u_e = U_0` pour calculer :math:`\delta_1`.

1. Montrer par conservation du débit que
   :math:`u_e(x) = U_0\,\dfrac{h_0}{h(x) - 2\delta_1(x)}`. On pourra exploiter la
   symétrie par rapport à l'axe.
2. Calculer :math:`u_e(L)` pour deux plaques parallèles et :math:`U_0 = 40` m/s.
   Commenter.
3. On incline les deux plaques pour assurer :math:`u_e(L) = U_0`. Calculer l'angle
   :math:`\alpha` de chaque plaque, en supposant que les relations de plaque plane
   restent valides.
4. Avec cette inclinaison, calculer :math:`u_e(L)` pour :math:`U_1 = 10` m/s et
   :math:`U_2 = 60` m/s. Commenter.

.. admonition:: Corrigé
   :collapsible: closed

   1. Sur une demi-hauteur, le déficit de débit de la couche limite est
      :math:`\rho u_e\delta_1` :

      .. math::

         U_0\frac{h_0}{2} = u_e(x)\left( \frac{h(x)}{2} - \delta_1(x) \right)

   2. :math:`Re_L = 1{,}33\,10^7`, :math:`\delta_1(L) = 8{,}9` mm et
      :math:`u_e(L) = 41{,}0` m/s. La section effective diminue, l'écoulement
      accélère (+2,6 %) et la pression baisse.
   3. Il faut :math:`h(L) = h_0 + 2\delta_1(L)`, or
      :math:`h(L) = h_0 + 2L\tan\alpha`, donc :math:`\tan\alpha = \delta_1(L)/L`
      et :math:`\alpha \simeq 0{,}10°`.
   4. Avec :math:`h(L) = 0{,}718` m : pour :math:`U_1`,
      :math:`\delta_1(L) = 11{,}8` mm et :math:`u_e(L) = 10{,}08` m/s (+0,8 %) ; pour
      :math:`U_2`, :math:`\delta_1(L) = 8{,}2` mm et :math:`u_e(L) = 59{,}9` m/s
      (−0,2 %). L'angle n'est exact que pour une vitesse, mais
      :math:`\delta_1 \propto U_0^{-1/5}` varie peu.

Effet de sol d'une voiture de F1 (partiel 2024-2025)
----------------------------------------------------

Le fond plat d'une voiture est assimilé à une plaque de longueur
:math:`L = 3{,}5` m et de largeur :math:`l_s`, à une hauteur :math:`h_g = 25` mm de
la route. La voiture roule à :math:`u_0 = 370` km/h. En vitesse relative, la route
est assimilée à une ligne de glissement. L'écoulement est turbulent, avec
:math:`\delta_1 = 0{,}0475\,x/Re_x^{1/5}` et :math:`\nu = 1{,}5\,10^{-5}` m²/s.

1. Montrer que :math:`u_e(x) = u_0\,\dfrac{h_g}{h_g - \delta_1(x)}`.
2. Donner l'expression de :math:`P(x)`.
3. La pression sur l'autre face de la plaque est :math:`P_0`. Donner l'expression
   de la résultante :math:`F_p` des efforts de pression. Dans quel sens
   s'applique-t-elle ?
4. On remplace :math:`P(x)` par :math:`P_m = \dfrac{P_0 + P(L)}{2}`. En déduire
   :math:`C_L = \dfrac{F_p}{\frac{1}{2}\rho u_0^2 S}`.

.. admonition:: Corrigé
   :collapsible: closed

   1. Seule la plaque porte une couche limite :
      :math:`u_0 h_g = u_e(x)\,(h_g - \delta_1(x))`.
   2. On applique Bernoulli hors de la couche limite, puis
      :math:`\partial P/\partial y = 0` dans la couche limite :

      .. math::

         P(x) = P_0 + \frac{1}{2}\rho u_0^2
           \left[ 1 - \left( \frac{h_g}{h_g - \delta_1(x)} \right)^2 \right]

   3. :math:`F_p = l_s\displaystyle\int_0^L (P_0 - P(x))\,dx`. Comme
      :math:`P(x) < P_0`, l'effort est dirigé vers le sol (déportance).
   4. .. math::

         C_L = \frac{P_0 - P_m}{\frac{1}{2}\rho u_0^2}
           = \frac{1}{2}\left[ \left( \frac{h_g}{h_g - \delta_1(L)} \right)^2
             - 1 \right]

      Avec :math:`Re_L = 2{,}4\,10^7`, :math:`\delta_1(L) = 5{,}6` mm et
      :math:`u_e(L) = 132` m/s, :math:`C_L \simeq 0{,}33`.

Spoiler de dragster (partiel 2021-2022)
---------------------------------------

Un spoiler est assimilé à une plaque plane turbulente de longueur
:math:`L = 80` cm. La vitesse est :math:`u_e = 500` km/h, la paroi est à la
température ambiante :math:`T_p = T_e = 300` K et la pression est
:math:`P = 10^5` Pa. On donne :math:`r_g = 287{,}05` J/K/kg, :math:`\gamma = 1{,}4`,
:math:`C_p = 1004{,}6` J/K/kg et :math:`\nu = 1{,}5\,10^{-5}` m²/s.

1. Calculer :math:`M_e` et :math:`\rho_e`.
2. Calculer :math:`T_f` (:math:`r = 0{,}9`).
3. Calculer :math:`C_f(L)` (:math:`f_c = 0{,}998`).
4. En déduire :math:`\Phi_p(L)` (:math:`s = 1{,}24`).
5. Calculer la traînée d'une face par unité d'envergure.

.. admonition:: Corrigé
   :collapsible: closed

   1. :math:`M_e = 0{,}4` et :math:`\rho_e = P/(r_g T_e) = 1{,}16` kg/m³.
   2. :math:`T_f = 308{,}6` K.
   3. :math:`Re_L = 7{,}41\,10^6` et :math:`C_f = 2{,}50\,10^{-3}`.
   4. :math:`\Phi_p = s\dfrac{C_f}{2}\rho_e u_e C_p (T_p - T_f) = -2{,}16` kW/m² : le
      fluide chauffe la paroi, alors que :math:`T_p = T_e`.
   5. Avec :math:`C_f/2 = f_c\,d\theta_i/dx`, la traînée vaut
      :math:`f_c\rho_e u_e^2\theta_i(L) = 28` N/m.

Plaque refroidie en soufflerie hypersonique (partiel 2023-2024)
---------------------------------------------------------------

Une soufflerie fonctionne à :math:`M_e = 6`, :math:`T_i = 700` K et
:math:`P_i = 20` bar. Une plaque plane laminaire est refroidie à l'azote, avec
:math:`\Phi_p = -10` kW/m² en :math:`x = 0{,}1` m. On donne
:math:`\nu = 1{,}13\,10^{-4}` m²/s, :math:`r = 0{,}85`, :math:`f_c = 0{,}975`,
:math:`s = 1{,}24` et les mêmes propriétés de l'air que dans l'exercice précédent.

1. Déterminer la température statique, la pression statique et la masse volumique.
2. Calculer :math:`u_e` et :math:`Re_x` en :math:`x = 0{,}1` m.
3. Calculer :math:`T_f`, puis :math:`C_h`.
4. En déduire :math:`T_p` et :math:`T_p/T_f`.

.. admonition:: Corrigé
   :collapsible: closed

   1. :math:`T_e = T_i\left(1 + \frac{\gamma-1}{2}M_e^2\right)^{-1} = 85{,}4` K,
      :math:`P = 1267` Pa et :math:`\rho_e = 0{,}052` kg/m³.
   2. :math:`u_e = 1111` m/s et :math:`Re_x = 9{,}83\,10^5`.
   3. :math:`T_f = 608` K, :math:`C_f = 6{,}53\,10^{-4}` et
      :math:`C_h = 4{,}05\,10^{-4}`.
   4. :math:`T_p - T_f = \dfrac{\Phi_p}{\rho_e u_e C_p C_h} = -428` K, donc
      :math:`T_p = 180` K et :math:`T_p/T_f = 0{,}3`.

Missile hypersonique : préparation d'un calcul CFD (partiel 2024-2025)
----------------------------------------------------------------------

.. figure:: /_static/figures/couche-limite/missile.png
   :width: 60%
   :alt: Missile de longueur 4 m à Mach 4

Le missile est assimilé à une plaque plane turbulente de longueur :math:`L = 4` m,
avec :math:`M = 4`, :math:`T_e = 200` K, :math:`\rho = 0{,}41` kg/m³ et
:math:`\nu = 3{,}4\,10^{-5}` m²/s.

1. Calculer la température de la paroi sans système de régulation. Conclure sur le
   besoin de refroidir ou de chauffer, et proposer une solution.
2. Calculer :math:`C_f(L)` avec :math:`f_c = 0{,}64` (paroi à 400 K).
3. On impose :math:`T_p = 400` K. Calculer :math:`C_h` puis :math:`\Phi_p(L)`.
4. Déterminer la hauteur :math:`y_1` de première maille pour :math:`y^+ = 0{,}2`.

.. admonition:: Corrigé
   :collapsible: closed

   1. Sans flux, la paroi est à :math:`T_f = 776` K (:math:`r = 0{,}9`). Il faut la
      refroidir, par exemple en faisant circuler le carburant derrière la paroi.
   2. :math:`u_e = 1134` m/s, :math:`Re_L = 1{,}33\,10^8` et
      :math:`C_f(L) = 0{,}90\,10^{-3}`.
   3. Avec :math:`s = 1{,}24`, :math:`C_h = 5{,}6\,10^{-4}` et
      :math:`\Phi_p = -98` kW/m². La paroi reçoit de la chaleur du fluide, il faut
      l'évacuer.
   4. :math:`u_\tau = u_e\sqrt{C_f/2} = 24{,}0` m/s et
      :math:`y_1 = y^+\nu/u_\tau = 0{,}28` µm.

Traînée d'un hydrofoil (partiel 2024-2025)
------------------------------------------

Une plaque de longueur :math:`L = 20` cm et de largeur :math:`H = 6` m se déplace
dans l'eau à :math:`u_e = 30` nœuds (1 nœud = 1,85 km/h), avec
:math:`\rho = 1030` kg/m³ et :math:`\nu = 1{,}3\,10^{-6}` m²/s. La couche limite est
laminaire jusqu'à :math:`x_{tr}`, puis turbulente. La partie turbulente est décrite
par une couche limite qui commencerait en un point fictif ; on note
:math:`\overline{x}` la distance à ce point, et

.. math::

   \theta_{tur}(\overline{x}) = k_{3}\,\frac{\overline{x}}{Re_{\overline{x}}^{s_0}}, \qquad
   k_3 = 0{,}037, \quad s_0 = 1/5

1. Simplifier l'équation de von Kármán, puis justifier la continuité de
   :math:`\theta` au point de transition.
2. La transition a lieu à :math:`Re_{x_{tr}} = 500\,000`. En déduire
   :math:`x_{tr}` puis :math:`\theta_{tr}`.
3. Calculer la traînée :math:`T_1` de la partie laminaire.
4. Montrer que
   :math:`\overline{x}_{tr} = \left( \dfrac{\theta_{tr}}{k_3}\left(\dfrac{u_e}{\nu}\right)^{s_0} \right)^{\frac{1}{1 - s_0}}`.
5. Calculer :math:`\overline{x}_{tr}` et la position :math:`\overline{x}_L` de la fin de la plaque.
6. Montrer que la traînée de la partie turbulente est
   :math:`T_2 = 2\rho u_e^2 H\,(\theta(\overline{x}_L) - \theta_{tr})` et la calculer.
7. Comparer la traînée totale au cas entièrement turbulent.

.. admonition:: Corrigé
   :collapsible: closed

   1. :math:`d\theta/dx = C_f/2`. Un saut de :math:`\theta` donnerait un frottement
      infini en :math:`x_{tr}`.
   2. :math:`u_e = 15{,}4` m/s, :math:`x_{tr} = 4{,}2` cm et
      :math:`\theta_{tr} = 0{,}664\,x_{tr}/\sqrt{Re_{x_{tr}}} = 3{,}96\,10^{-5}` m.
   3. Sur deux faces, :math:`T_1 = 2\rho u_e^2 H\theta_{tr} = 116` N.
   4. On inverse :math:`\theta_{tr} = k_3\,\overline{x}_{tr}\,(u_e\overline{x}_{tr}/\nu)^{-s_0}`.
   5. :math:`\overline{x}_{tr} = 1{,}14` cm et
      :math:`\overline{x}_L = \overline{x}_{tr} + L - x_{tr} = 16{,}9` cm.
   6. On intègre :math:`\tau_p = \rho u_e^2\,d\theta/dx` entre :math:`\overline{x}_{tr}` et
      :math:`\overline{x}_L`, sur deux faces. Avec
      :math:`\theta(\overline{x}_L) = 3{,}44\,10^{-4}` m, :math:`T_2 = 893` N.
   7. :math:`T_1 + T_2 = 1009` N, contre 1154 N en entièrement turbulent, soit
      14 % de plus.
